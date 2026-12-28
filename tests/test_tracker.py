import csv
import tempfile
import unittest
from datetime import date
from pathlib import Path
from procureflow.tracker import generate_report

class TrackerTests(unittest.TestCase):
    def test_follow_up_reasons_and_closed_exclusion(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "report.csv"
            count = generate_report("data/sample_purchase_orders.csv", str(output), date(2026, 12, 28))
            with output.open(encoding="utf-8-sig", newline="") as file:
                rows = list(csv.DictReader(file))
            self.assertEqual(count, 3)
            self.assertEqual([r["po_number"] for r in rows], ["PO-1001", "PO-1002", "PO-1003"])
            self.assertEqual(rows[0]["delivery_flag"], "Overdue")
            self.assertEqual(rows[1]["delivery_flag"], "Due soon")
            self.assertEqual(rows[2]["follow_up_reason"], "Acknowledgement missing")

if __name__ == "__main__":
    unittest.main()
