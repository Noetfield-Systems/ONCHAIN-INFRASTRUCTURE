import copy
import json
import unittest
from pathlib import Path
from engine import analyze
FIXTURE=json.loads((Path(__file__).resolve().parents[1]/"fixtures"/"example.json").read_text())
class SpecialistTests(unittest.TestCase):
    def test_match_is_not_payment(self):
        r=analyze(FIXTURE); self.assertEqual(r["records"][0]["status"],"candidate_match"); self.assertFalse(r["payment_settled"])
    def test_wrong_chain(self):
        d=copy.deepcopy(FIXTURE); d["receipts"][0]["chain"]=1
        self.assertEqual(analyze(d)["records"][0]["status"],"pending_or_mismatch")
    def test_duplicate(self):
        d=copy.deepcopy(FIXTURE); d["receipts"].append(d["receipts"][0])
        with self.assertRaises(ValueError): analyze(d)
