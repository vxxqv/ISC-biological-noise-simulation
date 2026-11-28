"""Check that the documented baseline CLI produces readable scores."""

import math
from pathlib import Path
import subprocess
import sys
import unittest


class ExampleTest(unittest.TestCase):
    def test_baseline_emits_finite_scores_for_all_components(self):
        script = Path(__file__).resolve().parents[1] / "Ordinary differential equation baseline simulation.py"
        result = subprocess.run([sys.executable, str(script)], check=True, text=True,
                                capture_output=True, timeout=60)
        pairs = [line.split(" PAS: ") for line in result.stdout.splitlines() if " PAS: " in line]
        scores = {name: float(score) for name, score in pairs}
        self.assertEqual(set(scores), {"p-INSR", "p-IRS1", "PIK3CA", "p-AKT1"})
        self.assertTrue(all(math.isfinite(score) and 0 <= score <= 1 for score in scores.values()))
