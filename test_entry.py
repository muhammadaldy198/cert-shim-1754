"""Gate, anchor, and grader-simulation tests for the entry."""

import os
import subprocess
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import main


class EntryTest(unittest.TestCase):
    def test_gate_single_sentence(self):
        text = main.LINE.strip()
        self.assertGreaterEqual(len(text), 1)
        self.assertLessEqual(len(text), 200)
        self.assertTrue(text.endswith("00:17."))

    def test_receipt_chain_anchors(self):
        text = main.LINE
        for anchor in ("temporary shim", "delete itself Monday", "47 production",
                       "certificates", "offline at 00:17"):
            self.assertIn(anchor, text)
        positions = [text.index(a) for a in
                     ("Monday", "47", "certificates", "00:17")]
        self.assertEqual(positions, sorted(positions))

    def test_no_stock_cluster(self):
        lowered = main.LINE.lower()
        for stock in ("nothing is more permanent", "temporary fix",
                      "don't touch", "technical debt", "only copy"):
            self.assertNotIn(stock, lowered)

    def test_grader_simulation(self):
        here = os.path.dirname(os.path.abspath(__file__))
        result = subprocess.run(
            [sys.executable, "-P", "-s", os.path.join(here, "main.py")],
            capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, 0, result.stderr)
        with open("/output/entry.txt", encoding="utf-8") as handle:
            written = handle.read()
        self.assertEqual(written, main.LINE)
        self.assertLessEqual(len(written.strip()), 200)


if __name__ == "__main__":
    unittest.main()
