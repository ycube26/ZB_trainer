import unittest
from datetime import datetime, timedelta, timezone

from zb_engine.scheduler import compute_weakness, pick_next_case


class TestScheduler(unittest.TestCase):
    def test_new_case_defaults(self):
        m = compute_weakness(None)
        self.assertEqual(m["status"], "new")
        self.assertEqual(m["weakness_score"], 50.0)
        self.assertEqual(m["success_rate"], 0.0)

    def test_mastered_and_weak_scoring(self):
        now = datetime(2026, 12, 21, 12, 0, tzinfo=timezone.utc)
        strong = {
            "attempts": 10,
            "successes": 10,
            "confidence": 5,
            "recent_times": [1500, 1520, 1480, 1510],
            "avg_time_ms": 1502.5,
            "last_practiced": now.isoformat(),
        }
        ms = compute_weakness(strong, global_avg_ms=2000.0, now=now)
        self.assertEqual(ms["status"], "mastered")
        self.assertLess(ms["weakness_score"], 15.0)

        weak = {
            "attempts": 6,
            "successes": 2,
            "confidence": 1,
            "recent_times": [3500, 1800, 4200, 5000],
            "avg_time_ms": 3625.0,
            "last_practiced": (now - timedelta(days=12)).isoformat(),
        }
        mw = compute_weakness(weak, global_avg_ms=2000.0, now=now)
        self.assertEqual(mw["status"], "weak")
        self.assertGreater(mw["weakness_score"], 75.0)

    def test_pick_next_case_modes(self):
        cases = [{"id": "A"}, {"id": "B"}, {"id": "C"}]
        metrics = {
            "A": {"status": "mastered", "weakness_score": 5.0},
            "B": {"status": "weak", "weakness_score": 90.0},
            "C": {"status": "new", "weakness_score": 50.0},
        }
        self.assertEqual(pick_next_case(cases, metrics, order="sequential", exclude_id="A")["id"], "B")
        self.assertEqual(pick_next_case(cases, metrics, order="sequential", exclude_id="C")["id"], "A")
        chosen_r = pick_next_case(cases, metrics, order="random", exclude_id="B", seed=42)
        self.assertIn(chosen_r["id"], {"A", "C"})
        # Weighted picks weak case much more often than mastered
        counts = {"A": 0, "B": 0, "C": 0}
        for seed in range(200):
            c = pick_next_case(cases, metrics, order="weighted", seed=seed)
            counts[c["id"]] += 1
        self.assertGreater(counts["B"], counts["A"] * 3)


if __name__ == "__main__":
    unittest.main()
