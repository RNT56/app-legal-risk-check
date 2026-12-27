"""Synthetic structure tests only. Never reuse these values for a real project."""
import datetime
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from check_release import DECISIONS, evaluate, start_record, remedy, report_errors

DAY = datetime.date.today().isoformat()
REV = "synthetic-42"


def fixture():
    decisions = {key: {"status": "na", "evidence": "test-inventory/1",
                       "reason": "Synthetic structure test only", "sources": ["source1"]}
                 for key in sorted(DECISIONS)}
    decisions["privacy"].update(status="applies", surfaces=["privacy"])
    checks = [{"locale": lang, "observed_locale": lang, "status": 200,
               "expected_path": path, "path": path, "heading": title, "expected_heading": title,
               "content": copy, "passed": True, "evidence": "test/" + lang}
              for lang, path, title, copy in [
                  ("de", "/datenschutz", "Datenschutz", "Fiktiver Testinhalt"),
                  ("en", "/en/privacy", "Privacy", "Fictional test fixture")]]
    return {"project": "test-only", "environment": "fixture", "revision": REV,
            "reviewed": DAY, "locales": ["de", "en"], "blockers": [],
            "review": {key: "synthetic-review/1" for key in
                       ("operator_facts", "coverage", "law", "runtime", "copy_parity")},
            "decisions": decisions,
            "sources": [{"id": "source1", "url": "https://eur-lex.europa.eu/eli/reg/2016/679",
                         "checked": DAY, "provision": "Art. 13", "effective": "fixture-only"}],
            "flows": [{"id": "delivery", "purpose": "delivery", "basis": "ledger/1",
                       "access": "ledger/2", "recipients": "ledger/3", "retention": "ledger/4",
                       "transfers": "ledger/5", "evidence": "fixture/1", "surfaces": ["privacy"]}],
            "surfaces": [{"id": "privacy", "kind": "web", "checks": checks}]}


class Tests(unittest.TestCase):
    def test_findings_have_distinct_action_paths(self):
        d = fixture()
        d["flows"][0].update(transfers="unknown", retention="unknown")
        d["surfaces"][0]["checks"][0].update(status=503, content="Interim notice")
        d["surfaces"][0]["checks"][1].update(content="[name missing]")
        errors = evaluate(d, REV)
        self.assertEqual(len(errors), 5)
        self.assertEqual(len(set(map(remedy, errors))), 4)
        out = io.StringIO()
        report_errors(errors, out)
        for error in errors:
            self.assertIn(error, out.getvalue())
        self.assertEqual(out.getvalue().count("NEXT "), 4)

    def test_cli_advice_does_not_disclose_values_or_clear_blockers(self):
        d = fixture()
        d["blockers"].append("privateValue")
        d["surfaces"][0]["checks"][0].update(content="privateValue [name missing]")
        d["decisions"]["privateValue"] = {"status": "unknown", "evidence": "privateValue"}
        with tempfile.TemporaryDirectory() as folder:
            f = Path(folder, "record.json")
            f.write_text(json.dumps(d))
            result = subprocess.run([sys.executable, "-B", str(Path(__file__).with_name("check_release.py")),
                                     str(f), "--revision", REV], capture_output=True)
            self.assertEqual(result.returncode, 1)
            self.assertNotIn(b"privateValue", result.stdout + result.stderr)
            self.assertIn(b"NEXT ", result.stderr)

    def test_scaffold_blocks(self):
        self.assertTrue(evaluate(start_record(REV), REV))

    def test_flow_cannot_cite_imprint_only(self):
        d = fixture()
        d["surfaces"].append(dict(d["surfaces"][0], id="imprint"))
        d["decisions"]["identity"].update(status="applies", surfaces=["imprint"])
        d["flows"][0]["surfaces"] = ["imprint"]
        self.assertTrue(evaluate(d, REV))

    def test_complete(self):
        self.assertEqual(evaluate(fixture(), REV), [])

    def test_platforms(self):
        d = fixture()
        d["surfaces"][0]["kind"] = "native"
        d["decisions"]["device"].update(status="applies", surfaces=["choice"])
        d["surfaces"].append({"kind": "control", "id": "choice",
                              "checks": [{"passed": True, "evidence": "choice-test"}]})
        self.assertEqual(evaluate(d, REV), [])
        d["surfaces"][1]["checks"][0]["passed"] = False
        self.assertTrue(evaluate(d, REV))

    def test_revision(self):
        self.assertTrue(evaluate(fixture(), "different-build"))

    def test_false_greens(self):
        for change in ({"status": 503}, {"content": "Publisher [Name eintragen]"},
                       {"content": "Postanschrift derzeit nicht angegeben."},
                       {"content": "These details are pending confirmation."},
                       {"content": "[postcode and city missing]"}, {"content": "Vorläufige Angaben"},
                       {"content": ""}, {"heading": "Home"}, {"path": "/"},
                       {"observed_locale": "en"}, {"passed": "true"}, {"evidence": None}):
            with self.subTest(change=change):
                d = fixture()
                d["surfaces"][0]["checks"][0].update(change)
                self.assertTrue(evaluate(d, REV))

    def test_incomplete(self):
        for change in (lambda d: d["flows"][0].pop("recipients"),
                       lambda d: d["flows"][0].update(surfaces=["absent"]),
                       lambda d: d["sources"][0].update(checked="2000-01-01"),
                       lambda d: d["decisions"].pop("ai"),
                       lambda d: d["decisions"]["contracts"].update(status="unknown"),
                       lambda d: d["surfaces"][0]["checks"].pop(),
                       lambda d: d["review"].update(operator_facts="unknown"),
                       lambda d: d["surfaces"].append(d["surfaces"][0]),
                       lambda d: d["blockers"].append("pending"), lambda d: d.pop("blockers"),
                       lambda d: d.update(flows=[]), lambda d: d.update(locales=[[]])):
            with self.subTest(change=change):
                d = fixture()
                change(d)
                self.assertTrue(evaluate(d, REV))

    def test_bad_json(self):
        with tempfile.TemporaryDirectory() as folder:
            f = Path(folder, "record.json")
            for body in ('{"key":"privateValue","key":0}', '{bad', '{"key":NaN}'):
                f.write_text(body)
                r = subprocess.run([sys.executable, "-B", str(Path(__file__).with_name("check_release.py")),
                                    str(f), "--revision", REV], capture_output=True)
                self.assertEqual(r.returncode, 2)
                self.assertNotIn(b"privateValue", r.stdout + r.stderr)


if __name__ == "__main__":
    unittest.main()
