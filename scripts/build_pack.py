#!/usr/bin/env python3
"""
build_pack.py - assemble the client-facing SEO Content Pack as one HTML (and optionally PDF).

Usage:
    python scripts/build_pack.py clients/the-shvet-salon            # -> dist/<client>.html
    python scripts/build_pack.py clients/the-shvet-salon --pdf      # + deliverables/<name>.pdf

Needs: pandoc (markdown -> HTML). --pdf additionally needs Node + Playwright (Chromium).

What it does
    * order: SEO-CONTENT-PACK.md -> keyword map -> cluster plan -> pillar -> supporting articles
    * strips YAML front matter and re-presents it as an "SEO snapshot" table above each article
    * replaces Mermaid blocks (not renderable in PDF) with a pointer to the repo
    * rewrites relative links: to packed documents -> in-page anchors; everything else -> GitHub URLs
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parent.parent
GITHUB = "https://github.com/Dhruv-patel0506/FUTURE_PE_03"
FM_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)
LINK_RE = re.compile(r"(?<!\!)\[([^\]]*)\]\(([^)\s]+)\)")

CSS = """
@page { size: A4; margin: 18mm 16mm 18mm 16mm; }
:root { --ink:#1f2328; --muted:#59636e; --line:#d8dee4; --accent:#8a3b5c; --soft:#fbf3f6; }
* { box-sizing: border-box; }
html { font-family: -apple-system, "Segoe UI", Roboto, "Noto Sans", Helvetica, Arial, sans-serif;
       color: var(--ink); line-height: 1.55; font-size: 10.5pt; }
body { max-width: 860px; margin: 0 auto; padding: 0 12px; }
h1 { font-size: 22pt; line-height: 1.2; margin: 0 0 10pt; color: var(--accent); }
h2 { font-size: 15pt; margin: 22pt 0 6pt; border-bottom: 1px solid var(--line); padding-bottom: 3pt; }
h3 { font-size: 12pt; margin: 14pt 0 4pt; }
p, li { orphans: 3; widows: 3; }
a { color: #0b5cad; text-decoration: none; }
blockquote { margin: 10pt 0; padding: 8pt 12pt; background: var(--soft); border-left: 4px solid var(--accent); }
blockquote p { margin: 4pt 0; }
table { border-collapse: collapse; width: 100%; margin: 10pt 0; font-size: 9.2pt; page-break-inside: avoid; }
th, td { border: 1px solid var(--line); padding: 4pt 6pt; vertical-align: top; text-align: left; }
th { background: #f6f8fa; }
code { font-family: ui-monospace, "SF Mono", Menlo, Consolas, monospace; font-size: 9pt; background: #f6f8fa; padding: 0 3px; border-radius: 3px; }
pre { background: #f6f8fa; padding: 8pt; overflow: hidden; white-space: pre-wrap; font-size: 8.4pt; line-height: 1.25; border-radius: 4px; }
pre code { background: none; padding: 0; }
hr { border: 0; border-top: 1px solid var(--line); margin: 16pt 0; }
section.doc { page-break-before: always; }
section.doc:first-of-type { page-break-before: auto; }
.snapshot { border: 1px solid var(--accent); border-radius: 6px; padding: 6pt 10pt; margin-bottom: 14pt; background: #fff; }
.snapshot p { margin: 0 0 4pt; font-weight: 600; color: var(--accent); font-size: 9pt; letter-spacing: .04em; text-transform: uppercase; }
.snapshot table { margin: 0; font-size: 8.8pt; }
.snapshot td:first-child { width: 22%; font-weight: 600; background: #fbfbfc; }
"""


def order(client: Path) -> list[Path]:
    files = [client / "SEO-CONTENT-PACK.md",
             client / "research" / "keyword-intent-map.md",
             client / "research" / "content-cluster-plan.md"]
    files += sorted((client / "content").glob("pillar-*.md"))
    files += sorted((client / "content" / "supporting").glob("*.md"))
    return [f for f in files if f.exists()]


def doc_id(path: Path) -> str:
    m = re.match(r"\d+-(.*)", path.stem)
    return "doc-" + (m.group(1) if m else path.stem.replace("pillar-", ""))


def snapshot(fm: dict) -> str:
    rows = [
        ("Page type", fm.get("page_type", "")),
        ("Title tag", f"{fm.get('title','')}  ({len(str(fm.get('title','')))} chars)"),
        ("Meta description", f"{fm.get('meta_description','')}  ({len(str(fm.get('meta_description','')))} chars)"),
        ("URL path", fm.get("url_path", "/" + str(fm.get("slug", "")))),
        ("Primary keyword", fm.get("primary_keyword", "")),
        ("Secondary keywords", "; ".join(fm.get("secondary_keywords", []))),
        ("Search intent", fm.get("intent", "")),
        ("Target length", f"{fm.get('target_words','')} words"),
        ("Primary CTA", fm.get("cta", "")),
    ]
    out = ['<div class="snapshot">', "", "SEO snapshot", "", "| | |", "|---|---|"]
    out += [f"| {k} | {str(v).replace('|', '\\|')} |" for k, v in rows]
    out += ["", "</div>", ""]
    return "\n".join(out)


def rewrite_links(md: str, src: Path, ids: dict[Path, str]) -> str:
    def fix(m: re.Match) -> str:
        text, target = m.group(1), m.group(2)
        if target.startswith(("http://", "https://", "mailto:", "tel:", "#")):
            return m.group(0)
        file_part, _, frag = target.partition("#")
        if not file_part:
            return m.group(0)
        resolved = (src.parent / file_part).resolve()
        if resolved in ids:
            return f"[{text}](#{ids[resolved]})"
        try:
            rel = resolved.relative_to(REPO)
        except ValueError:
            return text
        kind = "tree" if resolved.is_dir() or not resolved.suffix else "blob"
        return f"[{text}]({GITHUB}/{kind}/main/{rel.as_posix()}{('#' + frag) if frag else ''})"
    return LINK_RE.sub(fix, md)


def build(client: Path, out_html: Path):
    files = order(client)
    ids = {f.resolve(): doc_id(f) for f in files}
    parts = []
    for f in files:
        raw = f.read_text(encoding="utf-8")
        m = FM_RE.match(raw)
        snap = ""
        if m:
            snap = snapshot(yaml.safe_load(m.group(1)))
            raw = raw[m.end():]
        raw = re.sub(r"```mermaid\n.*?```", "*(Diagram: view the Mermaid chart in the GitHub repository version of this file.)*", raw, flags=re.S)
        raw = rewrite_links(raw, f, ids)
        # put the snapshot after the H1 so the title leads
        if snap:
            raw = re.sub(r"^(# .*\n)", lambda mm: mm.group(1) + "\n" + snap, raw, count=1, flags=re.M)
        parts.append(f'<section class="doc" id="{ids[f.resolve()]}">\n\n{raw}\n\n</section>\n')
    with tempfile.TemporaryDirectory() as td:
        md_path = Path(td) / "pack.md"
        css_path = Path(td) / "pack.css"
        md_path.write_text("\n".join(parts), encoding="utf-8")
        css_path.write_text(CSS, encoding="utf-8")
        out_html.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(
            ["pandoc", "-f", "gfm", "-t", "html5", "--standalone", "--embed-resources",
             f"--css={css_path}", "--metadata", "title=SEO Content Pack - The Shvet Salon & Academy",
             "--metadata", "lang=en-IN", "-o", str(out_html), str(md_path)],
            check=True)
    # pandoc injects its own <header> with the title; hide it (the pack has its own cover)
    html = out_html.read_text(encoding="utf-8")
    html = html.replace("</head>", "<style>header#title-block-header{display:none}</style></head>", 1)
    out_html.write_text(html, encoding="utf-8")
    print(f"wrote {out_html} ({out_html.stat().st_size // 1024} KB, {len(files)} documents)")


PDF_JS = r"""
const { chromium } = require('playwright');
(async () => {
  const [,, html, pdf] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + html, { waitUntil: 'load' });
  await p.pdf({ path: pdf, format: 'A4', printBackground: true,
    margin: { top: '16mm', bottom: '18mm', left: '14mm', right: '14mm' },
    displayHeaderFooter: true,
    headerTemplate: '<div></div>',
    footerTemplate: '<div style="font-size:8px;width:100%;text-align:center;color:#59636e;">The Shvet Salon & Academy - SEO Content Pack &nbsp;|&nbsp; <span class="pageNumber"></span> / <span class="totalPages"></span></div>' });
  await b.close();
})();
"""


def make_pdf(html: Path, pdf: Path):
    pdf.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        js = Path(td) / "pdf.js"
        js.write_text(PDF_JS, encoding="utf-8")
        subprocess.run(["node", str(js), str(html.resolve()), str(pdf.resolve())], check=True)
    print(f"wrote {pdf} ({pdf.stat().st_size // 1024} KB)")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("client_dir", type=Path)
    ap.add_argument("--pdf", action="store_true")
    a = ap.parse_args()
    client = a.client_dir.resolve()
    html = REPO / "dist" / f"{client.name}-seo-content-pack.html"
    build(client, html)
    if a.pdf:
        make_pdf(html, REPO / "deliverables" / "The-Shvet-Salon-SEO-Content-Pack.pdf")
    return 0


if __name__ == "__main__":
    sys.exit(main())
