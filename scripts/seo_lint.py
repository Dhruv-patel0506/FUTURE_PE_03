#!/usr/bin/env python3
"""
seo_lint.py - deterministic SEO / content-integrity checks for a content cluster.

Usage:
    python scripts/seo_lint.py clients/the-shvet-salon/content
    python scripts/seo_lint.py clients/the-shvet-salon/content --strict   # warnings fail too

What it checks (per page)
    front matter ........ required keys present
    title / meta ........ title <= 60 chars, meta 120-160 chars, both unique across the cluster
    headings ............ exactly one H1, no skipped levels, no duplicate H2s
    keyword placement ... primary keyword in title, meta, H1, first 100 words, >= 1 H2;
                          density sanity cap (no stuffing)
    structure ........... "quick answer" blockquote under H1, FAQ section with >= 4 questions,
                          FAQ answers 25-90 words
    length .............. body words vs `target_words` range
    links ............... relative .md links and #anchors resolve; cluster link rules
                          (supporting -> pillar exactly once, in first 40%; pillar -> every
                          supporting page once; <= 2 sideways links; no links in H1 or the
                          quick-answer block; no orphans)
    integrity ........... no placeholders (TODO, [VERIFY], NEEDS-FACT, lorem, {{ }}),
                          no prices (INR/Rs/rupee symbol + number) unless the brief allows,
                          no banned words from the client brief
    CTA ................. phone/booking CTA present in the closing section

Exit code: 0 = no errors; 1 = at least one error (or any warning with --strict).
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("PyYAML is required: pip install -r requirements.txt")

REQUIRED_KEYS = [
    "title", "meta_description", "slug", "primary_keyword", "secondary_keywords",
    "intent", "page_type", "target_words", "last_reviewed", "cta", "internal_links_out",
]
PLACEHOLDER_RE = re.compile(r"(\bTODO\b|\[VERIFY|NEEDS-FACT|lorem ipsum|\{\{|\}\})", re.I)
PRICE_RE = re.compile(r"(₹\s?\d|\bRs\.?\s?\d|\bINR\s?\d|\d\s?(?:rupees|rs\b))", re.I)
DEFAULT_BANNED = ["cheap", "miracle", "guaranteed", "100% safe", "permanent fix", "cure"]

FM_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*$", re.M)
LINK_RE = re.compile(r"(?<!\!)\[([^\]]+)\]\(([^)\s]+)\)")


class Page:
    def __init__(self, path: Path):
        self.path = path
        raw = path.read_text(encoding="utf-8")
        m = FM_RE.match(raw)
        self.fm: dict = {}
        self.body = raw
        self.fm_error = None
        if m:
            try:
                self.fm = yaml.safe_load(m.group(1)) or {}
            except yaml.YAMLError as e:  # pragma: no cover
                self.fm_error = str(e)
            self.body = raw[m.end():]
        else:
            self.fm_error = "missing front matter"
        self.errors: list[str] = []
        self.warnings: list[str] = []

    # -- helpers -------------------------------------------------------------
    def err(self, msg): self.errors.append(msg)
    def warn(self, msg): self.warnings.append(msg)

    @property
    def headings(self):
        return [(len(h), t, m.start()) for m in HEADING_RE.finditer(self.body)
                for h, t in [(m.group(1), m.group(2))]]


def github_slug(text: str) -> str:
    t = re.sub(r"<[^>]+>", "", text)
    t = re.sub(r"[*_`]", "", t)
    t = t.strip().lower()
    t = re.sub(r"[^\w\- ]", "", t, flags=re.U)      # drop punctuation/emoji, keep word chars
    return t.replace(" ", "-")


def anchors_of(page: Page) -> set[str]:
    seen: dict[str, int] = {}
    out = set()
    for _, text, _ in page.headings:
        s = github_slug(text)
        n = seen.get(s, 0)
        out.add(s if n == 0 else f"{s}-{n}")
        seen[s] = n + 1
    return out


def plain_text(md: str) -> str:
    md = re.sub(r"```.*?```", " ", md, flags=re.S)
    md = LINK_RE.sub(r"\1", md)
    md = re.sub(r"^#{1,6}\s+", "", md, flags=re.M)
    md = re.sub(r"[>*_`|]", " ", md)
    md = re.sub(r"^\s*-{3,}\s*$", " ", md, flags=re.M)
    return md


def word_count(md: str) -> int:
    return len(re.findall(r"[A-Za-z0-9₹'’\-]+", plain_text(md)))


def load_brief(content_dir: Path) -> dict:
    brief = content_dir.parent / "client-brief.md"
    if not brief.exists():
        return {}
    m = re.search(r"```yaml\n(.*?)\n```", brief.read_text(encoding="utf-8"), re.S)
    if not m:
        return {}
    try:
        return yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError:
        return {}


def section_after(page: Page, heading_regex: str):
    """Return text of the H2 section whose heading matches regex."""
    hs = page.headings
    for i, (lvl, text, pos) in enumerate(hs):
        if lvl == 2 and re.search(heading_regex, text, re.I):
            end = next((p for l, _, p in hs[i + 1:] if l <= 2), len(page.body))
            return page.body[pos:end]
    return None


def check_page(p: Page, brief: dict, banned: list[str]):
    fm = p.fm
    if p.fm_error:
        p.err(f"front matter: {p.fm_error}")
        return
    for k in REQUIRED_KEYS:
        if k not in fm or fm[k] in (None, "", []):
            p.err(f"front matter: missing '{k}'")
    kw = str(fm.get("primary_keyword", "")).lower()
    title = str(fm.get("title", ""))
    meta = str(fm.get("meta_description", ""))

    # title / meta
    if len(title) > 60: p.err(f"title is {len(title)} chars (max 60)")
    if not (120 <= len(meta) <= 160): p.err(f"meta description is {len(meta)} chars (want 120-160)")
    if kw and kw not in title.lower(): p.err("primary keyword missing from title")
    if kw and kw not in meta.lower(): p.err("primary keyword missing from meta description")
    if '"' in meta: p.warn("meta description contains double quotes (truncates badly)")

    # headings
    hs = p.headings
    h1s = [h for h in hs if h[0] == 1]
    if len(h1s) != 1: p.err(f"expected exactly 1 H1, found {len(h1s)}")
    prev = 0
    for lvl, text, _ in hs:
        if prev and lvl > prev + 1:
            p.err(f"heading level skipped before '{text}' (H{prev} -> H{lvl})")
        prev = lvl
    h2s = [t.lower() for l, t, _ in hs if l == 2]
    if len(h2s) != len(set(h2s)): p.err("duplicate H2 headings")
    if h1s:
        h1_text = h1s[0][1]
        if kw and kw not in h1_text.lower(): p.err("primary keyword missing from H1")
        if LINK_RE.search(h1_text): p.err("H1 contains a link")
        if len(h1_text) > 70: p.warn(f"H1 is {len(h1_text)} chars (prefer <= 70)")
    if kw and not any(kw in h for h in h2s): p.err("primary keyword missing from every H2")

    # first 100 words after H1
    if h1s:
        after_h1 = p.body[h1s[0][2]:]
        after_h1 = after_h1.split("\n", 1)[1] if "\n" in after_h1 else ""
        first100 = " ".join(re.findall(r"\S+", plain_text(after_h1))[:100]).lower()
        if kw and kw not in first100: p.err("primary keyword missing from first 100 words")

    # quick answer blockquote right under H1, without links
    m = re.search(r"^# .*\n+((?:>.*\n?)+)", p.body, re.M)
    if not m:
        p.err("no quick-answer blockquote directly under the H1")
    else:
        qa = m.group(1)
        if LINK_RE.search(qa): p.err("link inside the quick-answer block")
        n = word_count(qa)
        if not (30 <= n <= 70): p.warn(f"quick answer is {n} words (aim 40-60)")

    # density
    text_wc = word_count(p.body)
    occ = len(re.findall(re.escape(kw), p.body.lower())) if kw else 0
    if kw:
        density = occ * len(kw.split()) / max(text_wc, 1) * 100
        if density > 1.5: p.err(f"keyword density {density:.2f}% looks stuffed")
        if occ < 3: p.warn(f"primary keyword appears only {occ}x")

    # length
    m = re.findall(r"[\d,]+", str(fm.get("target_words", "")))
    if len(m) >= 2:
        lo, hi = (int(x.replace(",", "")) for x in m[:2])
        if text_wc < lo * 0.9: p.err(f"{text_wc} words is below target {lo}-{hi}")
        elif text_wc > hi * 1.1: p.warn(f"{text_wc} words is above target {lo}-{hi}")
    p.words = text_wc

    # FAQ
    faq = section_after(p, r"\bFAQs?\b")
    if not faq:
        p.err("no FAQ H2 section")
    else:
        qs = re.split(r"^### .*\n", faq, flags=re.M)
        q_titles = re.findall(r"^### (.*)\n", faq, flags=re.M)
        if len(q_titles) < 4: p.err(f"FAQ has {len(q_titles)} questions (need >= 4)")
        for t, ans in zip(q_titles, qs[1:]):
            n = word_count(ans)
            if not (25 <= n <= 90): p.warn(f"FAQ answer '{t[:40]}...' is {n} words (25-90)")
            if not t.strip().endswith("?"): p.warn(f"FAQ heading '{t[:40]}' is not a question")

    # integrity
    for m in PLACEHOLDER_RE.finditer(p.body): p.err(f"placeholder text found: '{m.group(0)}'")
    if not str(brief.get("price_policy", "")).lower().startswith("may quote"):
        for m in PRICE_RE.finditer(p.body): p.err(f"price-like text found: '{m.group(0)}' (brief forbids prices)")
    low = plain_text(p.body).lower()
    for b in banned:
        if re.search(rf"\b{re.escape(b.lower())}\b", low):
            p.err(f"banned word from brief: '{b}'")

    # CTA
    phone = re.sub(r"\D", "", str(brief.get("phone_public", "")))[-10:]
    if phone:
        tail = p.body[-900:]
        if phone[:2] + "-" + phone[2:] not in tail and phone not in re.sub(r"\D", "", tail):
            p.err("no phone/booking CTA in the closing section")
    if not re.search(r"@theshvet(salon|academy)", p.body[-900:]):
        p.warn("no social handle in the closing CTA")


def check_links(pages: list[Page], root: Path):
    by_path = {p.path.resolve(): p for p in pages}
    pillar = next((p for p in pages if p.fm.get("page_type") == "pillar"), None)
    if not pillar:
        for p in pages: p.err("no pillar page found in cluster")
        return
    supporting = [p for p in pages if p.fm.get("page_type") == "supporting"]
    inbound: dict[Path, set[Path]] = {p.path.resolve(): set() for p in pages}

    for p in pages:
        body_len = max(len(p.body), 1)
        pillar_links, sideways = [], []
        for m in LINK_RE.finditer(p.body):
            anchor, target = m.group(1), m.group(2)
            if target.startswith(("http://", "https://", "mailto:", "tel:")):
                continue
            file_part, _, frag = target.partition("#")
            tpath = (p.path.parent / file_part).resolve() if file_part else p.path.resolve()
            if file_part and not tpath.exists():
                p.err(f"broken link: {target}")
                continue
            if frag:
                tp = by_path.get(tpath)
                if tp and frag not in anchors_of(tp):
                    p.err(f"broken anchor: {target}")
            if file_part and tpath in by_path and tpath != p.path.resolve():
                inbound[tpath].add(p.path.resolve())
                if tpath == pillar.path.resolve():
                    pillar_links.append((m.start() / body_len, anchor))
                else:
                    sideways.append(anchor)
            if re.fullmatch(r"(click here|read more|here|this)", anchor.strip(), re.I):
                p.err(f"non-descriptive anchor text: '{anchor}'")

        if p in supporting:
            if len(pillar_links) != 1:
                p.err(f"expected exactly 1 link to the pillar, found {len(pillar_links)}")
            elif pillar_links[0][0] > 0.40:
                p.err(f"pillar link at {pillar_links[0][0]:.0%} of the page (must be in first 40%)")
            if len(sideways) > 2: p.err(f"{len(sideways)} sideways links (max 2)")
            if len(pillar_links) + len(sideways) < 1: p.err("no internal links")
        if p is pillar:
            for s in supporting:
                n = sum(1 for m in LINK_RE.finditer(p.body)
                        if (p.path.parent / m.group(2).partition("#")[0]).resolve() == s.path.resolve())
                if n != 1: p.err(f"expected exactly 1 link to {s.path.name}, found {n}")

    # declared vs actual links
    slug_to_path = {Path(p.fm.get("slug", p.path.stem)).name: p.path.resolve() for p in pages}
    for p in pages:
        declared = set(p.fm.get("internal_links_out") or [])
        actual = {q.path.stem for q in pages if q.path.resolve() in
                  {(p.path.parent / m.group(2).partition("#")[0]).resolve()
                   for m in LINK_RE.finditer(p.body) if m.group(2).partition("#")[0]}
                  and q is not p}
        actual_ids = {q.fm.get("slug") if q.fm.get("page_type") == "pillar" else q.path.stem for q in pages
                      if q.path.stem in actual}
        for d in declared - actual_ids:
            p.warn(f"front matter declares link to '{d}' but the body does not link it")
        for a in actual_ids - declared:
            p.warn(f"body links to '{a}' but front matter does not declare it")

    for p in pages:  # orphans
        if p is not pillar and not inbound[p.path.resolve()]:
            p.err("orphan page: no inbound internal links")
    if not all(pillar.path.resolve() in inbound[s.path.resolve()] or True for s in supporting):
        pass
    for s in supporting:
        if s.path.resolve() not in inbound[pillar.path.resolve()]:
            pillar.err(f"pillar has no inbound link from {s.path.name}")


def check_uniqueness(pages: list[Page]):
    for field in ("title", "meta_description", "slug", "primary_keyword"):
        seen: dict[str, Page] = {}
        for p in pages:
            v = str(p.fm.get(field, "")).strip().lower()
            if not v: continue
            if v in seen:
                p.err(f"duplicate {field} with {seen[v].path.name}")
            seen[v] = p


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("content_dir", type=Path)
    ap.add_argument("--strict", action="store_true", help="treat warnings as errors")
    a = ap.parse_args()
    root = a.content_dir.resolve()
    files = sorted(root.rglob("*.md"))
    if not files:
        print(f"no .md files in {root}")
        return 1
    brief = load_brief(root)
    banned = [w for w in (brief.get("words_to_avoid") or DEFAULT_BANNED)]
    pages = [Page(f) for f in files]
    for p in pages: check_page(p, brief, banned)
    check_links(pages, root)
    check_uniqueness(pages)

    tot_e = tot_w = 0
    print(f"\nSEO lint - {root.relative_to(Path.cwd()) if root.is_relative_to(Path.cwd()) else root}\n")
    print(f"{'page':<42}{'words':>7}  result")
    print("-" * 70)
    for p in pages:
        status = "FAIL" if p.errors else ("warn" if p.warnings else "ok")
        print(f"{p.path.name:<42}{getattr(p, 'words', 0):>7}  {status}")
        for e in p.errors: print(f"    ERROR  {e}")
        for w in p.warnings: print(f"    warn   {w}")
        tot_e += len(p.errors); tot_w += len(p.warnings)
    print("-" * 70)
    print(f"{len(pages)} pages · {tot_e} errors · {tot_w} warnings")
    return 1 if tot_e or (a.strict and tot_w) else 0


if __name__ == "__main__":
    sys.exit(main())
