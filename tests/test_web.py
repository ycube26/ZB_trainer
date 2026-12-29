import http.client
import json
import tempfile
import threading
import unittest
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from zb_web import ProgressStore, create_server


class TestZBWebApp(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.db_path = Path(self._tmp.name) / "progress.db"
        self.server = create_server(host="127.0.0.1", port=0, db_path=self.db_path, quiet=True)
        self.host, self.port = self.server.server_address[:2]
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=3)
        self._tmp.cleanup()

    def _request(self, method: str, path: str, payload: dict | None = None):
        conn = http.client.HTTPConnection(self.host, self.port, timeout=5)
        headers = {}
        body = None
        if payload is not None:
            body = json.dumps(payload).encode("utf-8")
            headers["Content-Type"] = "application/json"
        conn.request(method, path, body=body, headers=headers)
        resp = conn.getresponse()
        data = resp.read()
        resp_headers = {k.lower(): v for k, v in resp.getheaders()}
        conn.close()
        return resp.status, resp_headers, data

    def test_static_images_and_security(self):
        s, h, body = self._request("GET", "/")
        self.assertEqual(s, 200)
        self.assertEqual(h["x-content-type-options"], "nosniff")
        self.assertEqual(h["x-frame-options"], "DENY")
        self.assertIn(b"ZB Coach", body)
        for tab in (b"zbll-trainer", b"zbls-trainer", b"zbll-catalog", b"zbls-catalog"):
            self.assertIn(tab, body)

        for p, mime in (
            ("/static/styles.css", "text/css"),
            ("/static/cube_svg.js", "javascript"),
            ("/static/app.js", "javascript"),
        ):
            st, hd, _ = self._request("GET", p)
            self.assertEqual(st, 200, p)
            self.assertIn(mime, hd["content-type"])

        # Unknown routes return 404
        st_missing, _, _ = self._request("GET", "/static/nonexistent.js")
        self.assertEqual(st_missing, 404)

        # Path traversal blocked on /static
        st, _, bd = self._request("GET", "/static/../../zb_coach.py")
        self.assertIn(st, (403, 404))
        self.assertNotIn(b"def main()", bd)

    def test_health_and_catalog_filters(self):
        s, _, b = self._request("GET", "/api/health")
        self.assertEqual(s, 200)
        self.assertEqual(json.loads(b)["total_cases"], 798)

        s2, _, b2 = self._request("GET", "/api/catalog?type=ZBLL&group=T")
        self.assertEqual(s2, 200)
        d2 = json.loads(b2)
        self.assertEqual(len(d2["cases"]), 72)

        s_sune, _, b_sune = self._request("GET", "/api/catalog?type=ZBLL&group=Sune")
        self.assertEqual(s_sune, 200)
        self.assertEqual(len(json.loads(b_sune)["cases"]), 72)

        s_pll, _, b_pll = self._request("GET", "/api/catalog?type=ZBLL&group=PLL")
        self.assertEqual(s_pll, 200)
        self.assertEqual(len(json.loads(b_pll)["cases"]), 21)

        s_sb, _, b_sb = self._request("GET", "/api/catalog?type=ZBLS&group=Slot+Both")
        self.assertEqual(s_sb, 200)
        self.assertEqual(len(json.loads(b_sb)["cases"]), 17)

        s3, _, b3 = self._request("GET", "/api/catalog?type=ZBLS&group=VHLS")
        self.assertEqual(s3, 200)
        d3 = json.loads(b3)
        self.assertGreater(len(d3["cases"]), 0)

    def test_drill_attempts_prefs_and_dashboard(self):
        # Pick explicit ZBLL case
        s1, _, b1 = self._request(
            "POST",
            "/api/drill/next",
            {"case_id": "ZBLL:T:T1:1", "random_auf": True, "seed": 42},
        )
        self.assertEqual(s1, 200)
        d1 = json.loads(b1)
        self.assertEqual(d1["case"]["id"], "ZBLL:T:T1:1")
        self.assertTrue(d1["scramble"]["setup"])

        # Log attempt
        s2, _, b2 = self._request(
            "POST",
            "/api/attempts",
            {"case_id": "ZBLL:T:T1:1", "success": False, "time_ms": 2400},
        )
        self.assertEqual(s2, 201)
        self.assertEqual(json.loads(b2)["case"]["progress"]["attempts"], 1)

        # Save valid custom alg and notes
        s3, _, b3 = self._request(
            "POST",
            "/api/cases/prefs",
            {
                "case_id": "ZBLL:T:T1:1",
                "confidence": 2,
                "custom_alg": "(R U R' U') R' F R F'",
                "notes": "Adjacent swap",
            },
        )
        self.assertEqual(s3, 200)
        d3 = json.loads(b3)
        self.assertEqual(d3["case"]["active_alg"], "(R U R' U') R' F R F'")
        self.assertEqual(d3["scramble"]["setup"], "F R' F' R U R U' R'")

        # Invalid custom alg rejected with 400
        s4, _, _ = self._request(
            "POST",
            "/api/cases/prefs",
            {"case_id": "ZBLL:T:T1:1", "custom_alg": "R Q U'"},
        )
        self.assertEqual(s4, 400)

        # Dashboard reflects attempt
        s5, _, b5 = self._request("GET", "/api/dashboard")
        self.assertEqual(s5, 200)
        d5 = json.loads(b5)
        self.assertEqual(d5["summary"]["total_attempts"], 1)
        self.assertEqual(d5["summary"]["weak"], 1)
        self.assertEqual(d5["summary"]["streak_days"], 1)
        self.assertEqual(len(d5["weak_cases"]), 1)

    def test_multi_day_streak(self):
        with tempfile.TemporaryDirectory() as td:
            store = ProgressStore(Path(td) / "streak.db")
            base = datetime(2026, 12, 21, 10, 0, tzinfo=timezone.utc)
            for offset in (0, 1, 2, 4):  # 3 consecutive days (21, 20, 19), gap on 18
                store.record_attempt(
                    "ZBLL:T:T1:1", True, time_ms=1500, now=base - timedelta(days=offset)
                )
            self.assertEqual(store.compute_streak(today=date(2026, 12, 21)), 3)
            self.assertEqual(store.compute_streak(today=date(2026, 12, 22)), 3)
            self.assertEqual(store.compute_streak(today=date(2026, 12, 23)), 0)


if __name__ == "__main__":
    unittest.main()
