#!/usr/bin/env python3
"""
build_schema.py - generate JSON-LD structured data for a client's content cluster.

Usage:
    python scripts/build_schema.py clients/the-shvet-salon
    python scripts/build_schema.py clients/the-shvet-salon --site-url https://www.example.com

Writes to <client>/schema/:
    local-business.jsonld      sitewide HairSalon/LocalBusiness entity (from client-brief.md)
    <slug>.jsonld              per article: BlogPosting + FAQPage (+ BreadcrumbList when --site-url given)

Integrity rules (same philosophy as the prompts):
    * Only fields that exist in the client brief or the article are emitted.
      Unknown values (street address, opening hours, geo, price range, website URL, ratings)
      are OMITTED, never invented.
    * URL-bearing fields appear only when --site-url is supplied.
    * FAQ answers are taken verbatim from the article's FAQ section, so schema == visible content
      (a Google requirement for FAQ markup).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).parent))
from seo_lint import FM_RE, HEADING_RE, LINK_RE  # noqa: E402


def strip_md(text: str) -> str:
    text = LINK_RE.sub(r"\1", text)
    text = re.sub(r"[*_`]", "", text)
    text = re.sub(r"^>\s?", "", text, flags=re.M)
    return re.sub(r"\s+", " ", text).strip()


def load_brief(client: Path) -> dict:
    raw = (client / "client-brief.md").read_text(encoding="utf-8")
    m = re.search(r"```yaml\n(.*?)\n```", raw, re.S)
    return yaml.safe_load(m.group(1)) if m else {}


def known(v) -> bool:
    """A brief value counts as known only if it is non-empty and not the literal UNKNOWN."""
    return bool(v) and str(v).strip().upper() != "UNKNOWN"


def e164(phone: str) -> str | None:
    digits = re.sub(r"\D", "", phone or "")[-10:]
    return f"+91{digits}" if len(digits) == 10 else None


def local_business(brief: dict, site_url: str | None) -> dict:
    ig = (brief.get("handle_or_website") or {}).get("instagram")
    hub = (brief.get("handle_or_website") or {}).get("link_hub")
    same_as = [u for u in (ig, hub) if u]
    node = {
        "@context": "https://schema.org",
        "@type": "HairSalon",           # schema.org subtype of HealthAndBeautyBusiness / LocalBusiness
        "name": brief.get("business_name"),
        "description": re.sub(r"\s*\(@[^)]*\)", "", str(brief.get("business_type") or "")) or None,
        "telephone": e164(str(brief.get("phone_public", ""))),
        "address": {
            "@type": "PostalAddress",
            "addressLocality": brief.get("city"),
            "addressRegion": "Gujarat",
            "addressCountry": "IN",
            # streetAddress / postalCode are added below only when the owner has confirmed them
        },
        "areaServed": {"@type": "City", "name": brief.get("city")},
        "sameAs": same_as,
    }
    if known(brief.get("street_address")):
        node["address"]["streetAddress"] = brief["street_address"]
    if known(brief.get("postal_code")):
        node["address"]["postalCode"] = str(brief["postal_code"])
    website = (brief.get("handle_or_website") or {}).get("website")
    if site_url:
        node["url"] = site_url
    elif known(website) and str(website).startswith("http"):
        node["url"] = str(website).split()[0].strip('"')
    return {k: v for k, v in node.items() if v}


def faq_pairs(body: str) -> list[tuple[str, str]]:
    hs = [(len(m.group(1)), m.group(2), m.start(), m.end()) for m in HEADING_RE.finditer(body)]
    for i, (lvl, text, start, end) in enumerate(hs):
        if lvl == 2 and re.search(r"\bFAQs?\b", text, re.I):
            stop = next((s for l, _, s, _ in hs[i + 1:] if l <= 2), len(body))
            section = body[end:stop]
            parts = re.split(r"^### (.*)\n", section, flags=re.M)
            return [(parts[j].strip(), strip_md(parts[j + 1])) for j in range(1, len(parts) - 1, 2)]
    return []


def article_graph(fm: dict, body: str, brief: dict, site_url: str | None) -> dict:
    h1 = HEADING_RE.search(body).group(2)
    org = {"@type": "Organization", "name": brief.get("business_name")}
    stylist = brief.get("lead_stylist") or {}
    author = org
    if known(stylist.get("name")):      # real person byline only when the owner has supplied the name
        author = {"@type": "Person", "name": stylist["name"], "worksFor": org}
        if known(stylist.get("role")):
            author["jobTitle"] = stylist["role"]
    post = {
        "@type": "BlogPosting",
        "headline": h1,
        "description": fm["meta_description"],
        "keywords": ", ".join([fm["primary_keyword"], *fm.get("secondary_keywords", [])]),
        "inLanguage": "en-IN",
        "dateModified": str(fm["last_reviewed"]),
        # datePublished: set at go-live (the repo cannot know the publish date)
        "author": author,
        "publisher": org,
        "about": {"@type": "Thing", "name": fm["primary_keyword"]},
    }
    graph = [post]
    if site_url:
        base = site_url.rstrip("/")
        url = base + fm["url_path"]
        post["mainEntityOfPage"] = {"@type": "WebPage", "@id": url}
        graph.append({
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": base + "/"},
                {"@type": "ListItem", "position": 2, "name": "Blog", "item": base + "/blog/"},
                {"@type": "ListItem", "position": 3, "name": h1, "item": url},
            ],
        })
    faqs = faq_pairs(body)
    if faqs:
        graph.append({
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q,
                 "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs
            ],
        })
    return {"@context": "https://schema.org", "@graph": graph}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("client_dir", type=Path)
    ap.add_argument("--site-url", help="e.g. https://www.example.com (omit if the site URL is not known yet)")
    a = ap.parse_args()
    client = a.client_dir.resolve()
    brief = load_brief(client)
    out = client / "schema"
    out.mkdir(exist_ok=True)

    (out / "local-business.jsonld").write_text(
        json.dumps(local_business(brief, a.site_url), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    n = 1
    for f in sorted((client / "content").rglob("*.md")):
        raw = f.read_text(encoding="utf-8")
        m = FM_RE.match(raw)
        if not m:
            continue
        import yaml as _y
        fm = _y.safe_load(m.group(1))
        graph = article_graph(fm, raw[m.end():], brief, a.site_url)
        (out / f"{fm['slug']}.jsonld").write_text(
            json.dumps(graph, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        n += 1
    print(f"wrote {n} JSON-LD files to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
