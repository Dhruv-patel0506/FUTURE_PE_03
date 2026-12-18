#!/usr/bin/env python3
"""
verify_claims.py - prove that every salon-specific claim in the articles is traceable to a public source.

Usage:
    python scripts/verify_claims.py clients/the-shvet-salon

Reads  <client>/research/evidence/claims-register.yml  and  source-snapshot-*.json  and checks:
  1. every evidence quote appears VERBATIM in the saved source snapshot (whitespace-insensitive)
  2. every `used_in.phrase` appears in the named article (markdown emphasis ignored)
  3. every sensitive token (awards, numbers, brands) found in an article is covered by a claim for that file
  4. prints open issues (claims found but not used / conflicting) so nothing is hidden

Exit code 1 if any check 1-3 fails.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import yaml


def norm(s: str) -> str:
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s).strip().lower()


def strip_md(s: str) -> str:
    s = re.sub(r"[*_`]", "", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    return norm(s)


def snapshot_text(snap: dict, source: str) -> str:
    srcs, posts = snap["sources"], snap["posts"]
    if source.startswith("post:"):
        return posts[source.split(":", 1)[1]]["caption"]
    if source in ("ig:theshvetsalon", "ig:theshvetacademy"):
        return srcs[source]["biography"]
    if source == "linktree":
        return srcs["linktree"]["text"] + " " + srcs["linktree"]["tagline"]
    raise KeyError(source)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("client_dir", type=Path)
    a = ap.parse_args()
    client = a.client_dir.resolve()
    ev_dir = client / "research" / "evidence"
    reg = yaml.safe_load((ev_dir / "claims-register.yml").read_text(encoding="utf-8"))
    snap_file = sorted(ev_dir.glob("source-snapshot-*.json"))[-1]
    snap = json.loads(snap_file.read_text(encoding="utf-8"))

    failures: list[str] = []
    print(f"\nClaim verification - {client.name}  (snapshot: {snap_file.name}, retrieved {snap['retrieved']})\n")
    print(f"{'id':<5}{'evidence':<10}{'used in articles':<18}claim")
    print("-" * 100)

    articles = {p.relative_to(client).as_posix(): strip_md(p.read_text(encoding="utf-8").split("\n---\n", 1)[-1])
                for p in (client / "content").rglob("*.md")}
    covered: dict[str, list[str]] = {f: [] for f in articles}

    for c in reg["claims"]:
        ev_ok = 0
        for e in c["evidence"]:
            try:
                hit = norm(e["quote"]) in norm(snapshot_text(snap, e["source"]))
            except KeyError:
                hit = False
            if hit:
                ev_ok += 1
            else:
                failures.append(f"{c['id']}: quote not found in {e['source']}: {e['quote']!r}")
        use_ok = 0
        for u in c["used_in"]:
            body = articles.get(u["file"], "")
            if norm(u["phrase"]) in body:
                use_ok += 1
                covered[u["file"]].append(u["phrase"])
            else:
                failures.append(f"{c['id']}: phrase not found in {u['file']}: {u['phrase']!r}")
        ev_s = f"{ev_ok}/{len(c['evidence'])}"
        use_s = f"{use_ok}/{len(c['used_in'])}"
        flag = "OK " if ev_ok == len(c["evidence"]) and use_ok == len(c["used_in"]) else "FAIL"
        print(f"{c['id']:<5}{ev_s:<10}{use_s:<18}{c['claim'][:62]}  [{flag}]"
              + ("  *owner to confirm" if c["status"] == "owner-confirm" else ""))

    # sensitive-token coverage
    for f, body in articles.items():
        for tok in reg.get("sensitive_tokens", []):
            if norm(tok) in body and not any(norm(tok) in norm(ph) for ph in covered[f]):
                failures.append(f"{f}: sensitive token {tok!r} appears but no registered claim covers it")

    print("-" * 100)
    print("Open issues (found in public sources, intentionally NOT used in the articles):")
    for n in reg.get("not_used", []):
        ok = all(norm(e["quote"]) in norm(snapshot_text(snap, e["source"])) for e in n["evidence"])
        print(f"  {n['id']}: {n['claim']}\n        -> {n['action']}" + ("" if ok else "   [QUOTE NOT FOUND]"))
        if not ok:
            failures.append(f"{n['id']}: open-issue quote not found in snapshot")

    print("-" * 100)
    n_claims = len(reg["claims"])
    n_quotes = sum(len(c["evidence"]) for c in reg["claims"])
    print(f"{n_claims} claims · {n_quotes} verbatim evidence quotes · {len(articles)} articles · {len(failures)} failures")
    for f in failures:
        print("  FAIL", f)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
