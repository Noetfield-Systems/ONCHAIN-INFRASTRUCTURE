import unittest,copy,json
from pathlib import Path
from workbench import evaluate
FIXTURE=json.loads((Path(__file__).resolve().parents[1]/"fixtures/workbench.json").read_text())
class WorkbenchTests(unittest.TestCase):
    def test_partial(self):
        r=evaluate(FIXTURE); self.assertEqual(r["invoices"][0]["status"],"partial"); self.assertEqual(r["invoices"][0]["pending_amount"],60); self.assertFalse(r["settlement_verified"])
    def test_duplicate(self):
        d=copy.deepcopy(FIXTURE); d["events"].append(d["events"][0])
        self.assertEqual(evaluate(d)["duplicate_deliveries"],1)
    def test_conflict(self):
        d=copy.deepcopy(FIXTURE); d["events"].append(dict(d["events"][0],amount=41))
        with self.assertRaises(ValueError): evaluate(d)
