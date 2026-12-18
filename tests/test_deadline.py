import json, os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from datetime import date
from deadline_br.core import add_business_days, analyze, chart_svg, count_business_days, demo_result, easter, holidays, result_text, DISCLAIMER
from deadline_br.web import I18N, PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestDeadline(unittest.TestCase):
    def test_easter_and_movable(self):
        self.assertEqual(easter(2026), date(2026, 4, 5))
        h = holidays(2026)
        self.assertEqual(h[date(2026, 4, 3)], "Sexta-feira Santa")
        self.assertIn(date(2026, 12, 25), h)

    def test_demo_due_date(self):
        r = demo_result()
        self.assertEqual(r["due"], "2027-01-13")
        reasons = " ".join(x["reason"] for x in r["skipped"])
        self.assertIn("Natal", reasons)
        self.assertIn("extra/local", reasons)
        self.assertIn("weekend", reasons)

    def test_count_roundtrip(self):
        r = add_business_days(date(2026, 12, 18), 15, ["2026-12-24"])
        c = count_business_days(date(2026, 12, 18), date.fromisoformat(r["due"]), ["2026-12-24"])
        self.assertEqual(c["business_days"], 15)

    def test_validation_and_text(self):
        with self.assertRaises(ValueError):
            analyze({"business_days": 3})
        with self.assertRaises(ValueError):
            add_business_days(date(2026, 1, 1), -1)
        self.assertIn("does not replace a lawyer", DISCLAIMER)
        self.assertIn("vence 2027-01-13", result_text(demo_result(), "pt"))
        self.assertEqual(chart_svg(), chart_svg())


class TestI18n(unittest.TestCase):
    def test_dictionaries_equivalent(self):
        en = set(I18N["en"])
        for lang in ("pt", "es"):
            self.assertEqual(set(I18N[lang]), en)
            self.assertTrue(all(I18N[lang].values()))
        self.assertIn("não substitui advogado", I18N["pt"]["disclaimer"])
        self.assertIn("no sustituye a un abogado", I18N["es"]["disclaimer"])
        for needle in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "localStorage", 'lang="en"'):
            self.assertIn(needle, PAGE)

    def test_readmes(self):
        texts = {}
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                texts[f] = fh.read()
            for link in ("README.md", "README.pt-BR.md", "README.es.md", "assets/demo.gif"):
                self.assertIn(link, texts[f])
        self.assertIn("does **not** replace a lawyer", texts["README.md"])
        self.assertIn("**não** substitui advogado", texts["README.pt-BR.md"])
        self.assertIn("**no** sustituye a un abogado", texts["README.es.md"])


if __name__ == "__main__":
    unittest.main()
