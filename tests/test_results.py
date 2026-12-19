import csv
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
class ResultsTests(unittest.TestCase):
    def test_archived_results(self):
        for folder, count in [('baseline',33),('alternatives',65)]:
            with (ROOT/'experiments'/folder/'results.csv').open() as f:
                rows=list(csv.DictReader(f))
            self.assertEqual(len(rows),count)
            self.assertEqual(len({(r['scenario'],r['method']) for r in rows}),count)
            for r in rows:
                rate=float(r['rate'])
                self.assertAlmostEqual(rate,int(r['rejections'])/1000)
                self.assertTrue(0<=float(r['ci_low'])<=rate<=float(r['ci_high'])<=1)
    def test_no_approved_alternative(self):
        with (ROOT/'experiments/alternatives/results.csv').open() as f:
            rows=list(csv.DictReader(f))
        for method in {r['method'] for r in rows}:
            self.assertTrue(any(float(r['ci_high'])>.075 for r in rows if r['method']==method and float(r['effect'])==0))
