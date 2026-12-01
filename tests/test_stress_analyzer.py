import json
import sys
import threading
import unittest
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen
from http.server import HTTPServer

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from stress_analyzer import analyze_stress
from api_server import Handler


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
        with self.assertRaises(ValueError):
            analyze_stress(0, 1, 100)

    def test_negative_area_rejected(self):
        with self.assertRaises(ValueError):
            analyze_stress(1, -1, 100)

    def test_zero_allowable_rejected(self):
        with self.assertRaises(ValueError):
            analyze_stress(1, 1, 0)

    def test_string_rejected(self):
        with self.assertRaises(TypeError):
            analyze_stress("10", 1, 100)

    def test_boolean_rejected(self):
        with self.assertRaises(TypeError):
            analyze_stress(True, 1, 100)

    def test_nan_rejected(self):
        with self.assertRaises(ValueError):
            analyze_stress(float("nan"), 1, 100)

    def test_infinity_rejected(self):
        with self.assertRaises(ValueError):
            analyze_stress(1, float("inf"), 100)


class ApiIntegrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base_url = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=2)

    def post(self, body, path="/analyze"):
        request = Request(self.base_url + path, data=body,
                          headers={"Content-Type": "application/json"}, method="POST")
        try:
            with urlopen(request, timeout=3) as response:
                return response.status, json.loads(response.read())
        except HTTPError as error:
            return error.code, json.loads(error.read())

    def test_valid_request(self):
        status, result = self.post(b'{"force_n":30000,"area_mm2":200,"allowable_stress_mpa":150}')
        self.assertEqual(status, 200)
        self.assertEqual(result["decision"], "REVIEW")

    def test_malformed_json(self):
        status, _ = self.post(b"{bad json")
        self.assertEqual(status, 400)

    def test_missing_field(self):
        status, _ = self.post(b'{"force_n":10,"area_mm2":2}')
        self.assertEqual(status, 400)

    def test_wrong_json_shape(self):
        status, _ = self.post(b'[1,2,3]')
        self.assertEqual(status, 400)

    def test_invalid_value(self):
        status, _ = self.post(b'{"force_n":0,"area_mm2":2,"allowable_stress_mpa":100}')
        self.assertEqual(status, 400)

    def test_unknown_route(self):
        status, _ = self.post(b'{}', path="/unknown")
        self.assertEqual(status, 404)


if __name__ == "__main__":
    unittest.main()
