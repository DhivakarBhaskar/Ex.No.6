import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from stress_analyzer import analyze_stress


class StressAnalyzerTests(unittest.TestCase):
    def test_known_calculation(self):
        r = analyze_stress(30000, 200, 150)
        self.assertEqual(r["stress_mpa"], 150.0)
        self.assertEqual(r["factor_of_safety"], 1.0)
        self.assertEqual(r["decision"], "REVIEW")
    def test_exact_threshold_is_safe(self):
        self.assertEqual(analyze_stress(100, 1, 150)["decision"], "SAFE")
    def test_above_threshold_is_safe(self):
        self.assertEqual(analyze_stress(100, 1, 200)["decision"], "SAFE")
    def test_below_threshold_needs_review(self):
        self.assertEqual(analyze_stress(100, 1, 149)["decision"], "REVIEW")
    def test_zero_force_rejected(self):
        with self.assertRaises(ValueError): analyze_stress(0, 1, 100)
    def test_negative_area_rejected(self):
        with self.assertRaises(ValueError): analyze_stress(1, -1, 100)
    def test_zero_allowable_rejected(self):
        with self.assertRaises(ValueError): analyze_stress(1, 1, 0)
    def test_string_rejected(self):
        with self.assertRaises(TypeError): analyze_stress("10", 1, 100)
    def test_boolean_rejected(self):
        with self.assertRaises(TypeError): analyze_stress(True, 1, 100)
    def test_nan_rejected(self):
        with self.assertRaises(ValueError): analyze_stress(float("nan"), 1, 100)
    def test_infinity_rejected(self):
        with self.assertRaises(ValueError): analyze_stress(1, float("inf"), 100)


if __name__ == "__main__":
    unittest.main()
