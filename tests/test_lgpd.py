
import json
import os
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from ara1518_lgpd.core import analyze, demo, grafico_svg
from ara1518_lgpd.server import make_server
from ara1518_lgpd.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class CoreTests(unittest.TestCase):
    def test_demo_complete_and_letter(self):
        d = demo()
        self.assertEqual(d["completeness_pct"], 100)
        self.assertTrue(d["ready_to_send"])
        self.assertEqual(d["deadline_days"], 15)
        self.assertIn("Maria Example", d["letter"])
        self.assertIn("Shop Example Ltda.", d["letter"])
        self.assertIn("purchase history", d["letter"])

    def test_letter_in_three_languages(self):
        base = {"full_name": "Maria Example", "company": "Shop Example",
                "request_type": "deletion", "data_categories": ["contact data"],
                "jurisdiction": "BR"}
        en = analyze({**base, "language": "en"})["letter"]
        pt = analyze({**base, "language": "pt"})["letter"]
        es = analyze({**base, "language": "es"})["letter"]
        self.assertIn("deletion of my personal data", en)
        self.assertIn("eliminação dos meus dados pessoais", pt)
        self.assertIn("eliminación de mis datos personales", es)

    def test_missing_fields_placeholders_and_not_ready(self):
        d = analyze({"request_type": "access", "jurisdiction": "EU", "language": "en"})
        self.assertEqual(d["completeness_pct"], 0)
        self.assertFalse(d["ready_to_send"])
        self.assertEqual(sorted(d["missing_fields"]), ["company", "data_categories", "full_name"])
        self.assertIn("[FULL NAME]", d["letter"])
        self.assertEqual(d["deadline_days"], 30)

    def test_validation_errors(self):
        with self.assertRaises(ValueError):
            analyze({"request_type": "erase"})
        with self.assertRaises(ValueError):
            analyze({"jurisdiction": "US"})
        with self.assertRaises(ValueError):
            analyze({"language": "fr"})
        with self.assertRaises(ValueError):
            analyze({"data_categories": "contact"})

    def test_demo_deterministic_and_chart(self):
        self.assertEqual(json.dumps(demo(), sort_keys=True), json.dumps(demo(), sort_keys=True))
        svg = grafico_svg()
        self.assertIn("completeness_pct", svg)
        self.assertIn("#2dd4bf", svg)
        self.assertEqual(svg, grafico_svg())


class I18nTests(unittest.TestCase):
    def dict_keys(self, lang):
        start = PAGE.index(lang + ":{")
        rest = PAGE[start + len(lang) + 1:]
        end = rest.index("},\n")
        parsed = json.loads(rest[:end + 1])
        for k, v in parsed.items():
            self.assertTrue(isinstance(v, str) and v.strip(), f"{lang}.{k} empty")
        return sorted(parsed)

    def test_dictionaries_same_keys(self):
        en = self.dict_keys("en")
        self.assertGreaterEqual(len(en), 15)
        self.assertEqual(self.dict_keys("pt"), en)
        self.assertEqual(self.dict_keys("es"), en)

    def test_page_selector_default_no_cdn(self):
        for lang in ("en", "pt", "es"):
            self.assertIn(f'data-lang="{lang}"', PAGE)
        self.assertIn('localStorage.getItem("ara1518-lang")||"en"', PAGE)
        self.assertIn('<html lang="en">', PAGE)
        self.assertNotIn("https://", PAGE)

    def test_readmes_link_each_other(self):
        files = ["README.md", "README.pt-BR.md", "README.es.md"]
        for name in files:
            with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
                text = fh.read()
            head = text[:1400]
            for other in files:
                if other != name:
                    self.assertIn(other, head, f"{name} must link {other} at top")
            self.assertIn("assets/demo.gif", text)
            self.assertIn("127.0.0.1:15180", text)


class ServerTests(unittest.TestCase):
    def test_health_demo_build(self):
        server = make_server(port=0)
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health", timeout=5) as resp:
                self.assertEqual(json.load(resp), {"ok": True, "agente": "ara1518", "porta": 15180})
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/build",
                data=json.dumps({"full_name": "A", "company": "B", "request_type": "access",
                                 "data_categories": ["x"]}).encode(),
                headers={"Content-Type": "application/json"}, method="POST")
            with urllib.request.urlopen(req, timeout=5) as resp:
                self.assertTrue(json.load(resp)["ready_to_send"])
        finally:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    unittest.main()
