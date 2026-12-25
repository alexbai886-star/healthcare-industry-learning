import copy
import importlib.util
import json
import pathlib
import unittest

ROOT=pathlib.Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("validate_ledger", ROOT/"skills/healthcare-industry-learning/scripts/validate_ledger.py")
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

class ValidatorTests(unittest.TestCase):
    def setUp(self):
        self.data=json.loads((ROOT/"examples/synthetic-ledger.json").read_text(encoding="utf-8"))
    def errors(self):
        return m.validate(self.data,allow_synthetic=True)
    def test_valid(self):
        self.assertEqual(self.errors(),[])
    def test_synthetic_rejected_by_default(self):
        self.assertTrue(m.validate(self.data))
    def test_duplicate(self):
        self.data["events"][1]["event_id"]=self.data["events"][0]["event_id"]
        self.assertTrue(any("duplicate" in x for x in self.errors()))
    def test_outside_window(self):
        self.data["events"][0]["event_date"]="2025-01-05"
        self.assertTrue(any("outside window" in x for x in self.errors()))
    def test_wrong_tier(self):
        self.data["events"][0]["sources"][0]["source_class"]="S"
        self.assertTrue(any("primary evidence missing" in x for x in self.errors()))
    def test_missing_source(self):
        self.data["events"][0]["sources"]=[]
        self.assertTrue(self.errors())
    def test_missing_limitation(self):
        self.data["events"]=[]
        self.data["limitations"]=""
        self.assertTrue(self.errors())
    def test_incomplete_with_limitation(self):
        self.data["events"]=[]
        self.assertEqual(self.errors(),[])
    def test_placeholder_in_live(self):
        self.data["mode"]="live"
        self.assertTrue(any("placeholder" in x for x in self.errors()))
    def test_secondary_independence(self):
        e=self.data["events"][0]
        e["evidence_status"]="corroborated_secondary"
        s=e["sources"][0]
        s["source_class"]="S"
        e["sources"].append(copy.deepcopy(s))
        self.assertTrue(any("independent" in x for x in self.errors()))
    def test_invalid_status(self):
        self.data["events"][0]["evidence_status"]="watchlist"
        self.assertTrue(self.errors())
    def test_missing_field(self):
        del self.data["events"][0]["counter_signal"]
        self.assertTrue(self.errors())
    def test_date_order(self):
        self.data["events"][0]["sources"][0]["accessed_on"]="2026-01-01"
        self.assertTrue(any("before publication" in x for x in self.errors()))
    def test_disclosure_source_mismatch(self):
        self.data["events"][0]["sources"][0]["published_on"]="2026-01-04"
        self.assertTrue(any("disclosure date" in x for x in self.errors()))

    def test_secondary_whitespace_case(self):
        e=self.data["events"][0]
        e["evidence_status"]="corroborated_secondary"
        s=e["sources"][0]
        s.update(source_class="S",independence_group="Wire")
        e["sources"].append(dict(s,independence_group=" wire ",url="https://other.invalid/x"))
        self.assertTrue(any("independent" in x for x in self.errors()))

    def test_duplicate_secondary_url(self):
        e=self.data["events"][0]
        e["evidence_status"]="corroborated_secondary"
        s=e["sources"][0]
        s["source_class"]="S"
        e["sources"].append(dict(s,independence_group="another",url=s["url"]+"#top"))
        self.assertTrue(any("independent" in x for x in self.errors()))

    def test_live_placeholder_subdomain(self):
        self.data["mode"]="live"
        self.data["events"][0]["sources"][0]["url"]="https://news.example.org./a"
        self.assertTrue(any("events[0]" in x and "placeholder" in x for x in self.errors()))

    def test_invalid_authority(self):
        for url in ("https://bad host/a","https://domain.test:99999/a"):
            with self.subTest(url=url):
                self.data["events"][0]["sources"][0]["url"]=url
                self.assertTrue(any("invalid" in x for x in self.errors()))

    def test_optional_arrays(self):
        for key in ("watchlist","concept_updates","trend_updates"):
            self.data[key]={}
            self.assertTrue(any(key in x for x in self.errors()))

    def test_two_distinct_secondary(self):
        e=self.data["events"][0]
        e["evidence_status"]="corroborated_secondary"
        s=e["sources"][0]
        s["source_class"]="S"
        e["sources"].append(dict(s,independence_group="another",url="https://other.invalid/x"))
        self.assertEqual(self.errors(),[])

if __name__=="__main__":
    unittest.main()
