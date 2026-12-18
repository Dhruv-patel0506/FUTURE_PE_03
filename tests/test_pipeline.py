"""
Regression + mutation tests for the SEO pipeline.

Run:  python -m unittest discover -s tests -v

Each mutation test copies the real Shvet Salon cluster to a temp dir, breaks ONE thing, and asserts
that the right check fails - proving the checks can fail (a check that never fails proves nothing).
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
CLIENT = REPO / "clients" / "the-shvet-salon"
PY = sys.executable


def run(*args, cwd=REPO):
    p = subprocess.run([PY, *map(str, args)], cwd=cwd, capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.client = self.tmp / "client"
        shutil.copytree(CLIENT, self.client)
        self.content = self.client / "content"

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def edit(self, rel, fn):
        p = self.content / rel
        s = p.read_text(encoding="utf-8")
        t = fn(s)
        self.assertNotEqual(s, t, f"mutation did not change {rel}")
        p.write_text(t, encoding="utf-8")

    def lint(self):
        return run("scripts/seo_lint.py", self.content)

    def claims(self):
        return run("scripts/verify_claims.py", self.client)


class RealContentPasses(unittest.TestCase):
    def test_lint_clean(self):
        code, out = run("scripts/seo_lint.py", CLIENT / "content")
        self.assertEqual(code, 0, out)
        self.assertIn("6 pages · 0 errors · 0 warnings", out)

    def test_claims_verified(self):
        code, out = run("scripts/verify_claims.py", CLIENT)
        self.assertEqual(code, 0, out)
        self.assertIn("0 failures", out)

    def test_schema_is_up_to_date(self):
        """Committed JSON-LD must equal what the generator produces from the current articles."""
        tmp = Path(tempfile.mkdtemp())
        try:
            shutil.copytree(CLIENT, tmp / "c")
            shutil.rmtree(tmp / "c" / "schema")
            code, out = run("scripts/build_schema.py", tmp / "c")
            self.assertEqual(code, 0, out)
            for f in sorted((CLIENT / "schema").glob("*.jsonld")):
                self.assertEqual(json.loads(f.read_text()), json.loads((tmp / "c" / "schema" / f.name).read_text()),
                                 f"{f.name} is stale - run scripts/build_schema.py")
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_every_supporting_page_in_cluster_plan(self):
        plan = (CLIENT / "research" / "content-cluster-plan.md").read_text()
        for f in (CLIENT / "content").rglob("*.md"):
            self.assertIn(f.name, plan, f"{f.name} missing from cluster plan")


class LintMutations(Base):
    def test_price_is_rejected(self):
        self.edit("supporting/01-balayage-in-vadodara.md", lambda s: s + "\nBalayage starts at ₹4,500.\n")
        code, out = self.lint()
        self.assertEqual(code, 1); self.assertIn("price-like text", out)

    def test_banned_word_is_rejected(self):
        self.edit("supporting/01-balayage-in-vadodara.md", lambda s: s + "\nA miracle result.\n")
        code, out = self.lint()
        self.assertEqual(code, 1); self.assertIn("banned word", out)

    def test_placeholder_is_rejected(self):
        self.edit("supporting/03-wedding-makeup-in-vadodara.md", lambda s: s + "\n[VERIFY: opening hours]\n")
        code, out = self.lint()
        self.assertEqual(code, 1); self.assertIn("placeholder", out)

    def test_long_title_is_rejected(self):
        self.edit("supporting/04-curly-haircut-in-vadodara.md",
                  lambda s: re.sub(r"^title: .*$", 'title: "' + "Curly Haircut in Vadodara " * 4 + '"', s, count=1, flags=re.M))
        code, out = self.lint()
        self.assertEqual(code, 1); self.assertIn("title is", out)

    def test_skipped_heading_level_is_rejected(self):
        self.edit("supporting/05-hairdressing-course-in-vadodara.md",
                  lambda s: s.replace("## About The Shvet Academy", "#### About The Shvet Academy", 1))
        code, out = self.lint()
        self.assertEqual(code, 1); self.assertIn("heading level skipped", out)

    def test_broken_anchor_is_rejected(self):
        self.edit("pillar-best-salon-in-vadodara.md",
                  lambda s: s.replace("(#what-affects-salon-prices-in-vadodara)", "(#nope)", 1))
        code, out = self.lint()
        self.assertEqual(code, 1); self.assertIn("broken anchor", out)

    def test_missing_pillar_link_is_rejected(self):
        self.edit("pillar-best-salon-in-vadodara.md",
                  lambda s: re.sub(r"\[([^\]]+)\]\(supporting/02-hair-botox-in-vadodara\.md\)", r"\1", s))
        code, out = self.lint()
        self.assertEqual(code, 1); self.assertIn("02-hair-botox-in-vadodara.md, found 0", out)

    def test_keyword_missing_from_h1_is_rejected(self):
        self.edit("supporting/02-hair-botox-in-vadodara.md",
                  lambda s: re.sub(r"^# .*$", "# Smooth Hair Treatments Explained", s, count=1, flags=re.M))
        code, out = self.lint()
        self.assertEqual(code, 1); self.assertIn("primary keyword missing from H1", out)

    def test_duplicate_meta_is_rejected(self):
        meta = re.search(r'^meta_description: (.*)$', (self.content / "supporting/01-balayage-in-vadodara.md").read_text(), re.M).group(1)
        self.edit("supporting/02-hair-botox-in-vadodara.md",
                  lambda s: re.sub(r'^meta_description: .*$', "meta_description: " + meta, s, count=1, flags=re.M))
        code, out = self.lint()
        self.assertEqual(code, 1); self.assertIn("duplicate meta_description", out)


class ClaimMutations(Base):
    def test_fabricated_quote_is_rejected(self):
        reg = self.client / "research/evidence/claims-register.yml"
        reg.write_text(reg.read_text().replace('quote: "Balayage Expert"', 'quote: "World No.1 Balayage Expert"'), encoding="utf-8")
        code, out = self.claims()
        self.assertEqual(code, 1); self.assertIn("quote not found", out)

    def test_edited_article_claim_is_rejected(self):
        self.edit("supporting/01-balayage-in-vadodara.md",
                  lambda s: s.replace("150 finalists chosen from more than 50,000 entries", "500 finalists chosen from more than 90,000 entries"))
        code, out = self.claims()
        self.assertEqual(code, 1); self.assertIn("phrase not found", out)

    def test_unregistered_award_claim_is_rejected(self):
        self.edit("supporting/04-curly-haircut-in-vadodara.md",
                  lambda s: s + "\nOur team trained at Paris fashion week.\n")
        code, out = self.claims()
        self.assertEqual(code, 1); self.assertIn("sensitive token 'Paris'", out)


class FactsFlowThrough(Base):
    def test_name_and_address_reach_schema_when_supplied(self):
        """Filling the brief's UNKNOWN fields must flow into JSON-LD (and stay out while UNKNOWN)."""
        brief = self.client / "client-brief.md"
        text = brief.read_text(encoding="utf-8")
        self.assertIn("street_address: UNKNOWN", text)
        # while UNKNOWN: nothing invented
        code, out = run("scripts/build_schema.py", self.client)
        self.assertEqual(code, 0, out)
        lb = json.loads((self.client / "schema/local-business.jsonld").read_text())
        self.assertNotIn("streetAddress", lb["address"])
        art = json.loads((self.client / "schema/best-salon-in-vadodara.jsonld").read_text())
        self.assertEqual(art["@graph"][0]["author"]["@type"], "Organization")
        # once supplied: flows through
        text = text.replace("street_address: UNKNOWN", 'street_address: "12 Test Road"')
        text = text.replace("postal_code: UNKNOWN", 'postal_code: "390002"')
        text = text.replace("  name: UNKNOWN\n  role: UNKNOWN", '  name: "Test Stylist"\n  role: "Founder & Lead Colourist"')
        brief.write_text(text, encoding="utf-8")
        code, out = run("scripts/build_schema.py", self.client)
        self.assertEqual(code, 0, out)
        lb = json.loads((self.client / "schema/local-business.jsonld").read_text())
        self.assertEqual(lb["address"]["streetAddress"], "12 Test Road")
        self.assertEqual(lb["address"]["postalCode"], "390002")
        art = json.loads((self.client / "schema/best-salon-in-vadodara.jsonld").read_text())
        self.assertEqual(art["@graph"][0]["author"]["@type"], "Person")
        self.assertEqual(art["@graph"][0]["author"]["name"], "Test Stylist")



class RepoLinks(unittest.TestCase):
    def test_all_relative_markdown_links_and_anchors_resolve(self):
        """README/docs/prompts/content: every relative link and #anchor must resolve (GitHub-style slugs)."""
        sys.path.insert(0, str(REPO / "scripts"))
        from seo_lint import github_slug
        link = re.compile(r"(?<!\!)\[([^\]]*)\]\(([^)\s]+)\)")

        def anchors(f):
            txt = re.sub(r"```.*?```", "", f.read_text(encoding="utf-8"), flags=re.S)
            seen, out = {}, set()
            for m in re.finditer(r"^#{1,6}\s+(.*?)\s*$", txt, re.M):
                sl = github_slug(m.group(1)); n = seen.get(sl, 0)
                out.add(sl if n == 0 else f"{sl}-{n}"); seen[sl] = n + 1
            return out | set(re.findall(r'<a id="([^"]+)"', txt))

        problems = []
        for f in REPO.rglob("*.md"):
            if ".git" in f.parts:
                continue
            txt = re.sub(r"```.*?```", "", f.read_text(encoding="utf-8"), flags=re.S)
            for m in link.finditer(txt):
                t = m.group(2)
                if t.startswith(("http", "mailto:", "tel:")):
                    continue
                fp, _, frag = t.partition("#")
                tgt = (f.parent / fp).resolve() if fp else f.resolve()
                if not tgt.exists():
                    problems.append(f"{f.relative_to(REPO)}: broken link {t}")
                elif frag and tgt.suffix == ".md" and frag not in anchors(tgt):
                    problems.append(f"{f.relative_to(REPO)}: bad anchor {t}")
        self.assertEqual(problems, [], "\n".join(problems))


if __name__ == "__main__":
    unittest.main()
