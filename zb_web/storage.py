"""SQLite persistence for ZB Coach mastery, attempt timings, custom algs, and streaks."""

from __future__ import annotations

import sqlite3
import threading
from contextlib import closing
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from zb_engine.scheduler import compute_weakness

DEFAULT_DB_PATH = Path.home() / ".zb_coach" / "progress.db"


class ProgressStore:
    """Thread-safe SQLite store for ZBLL/ZBLS learning progress."""

    def __init__(self, db_path: Path | str | None = None) -> None:
        self.db_path = Path(db_path) if db_path is not None else DEFAULT_DB_PATH
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._lock = threading.Lock()
        self._init_schema()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self.db_path), timeout=10.0)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_schema(self) -> None:
        with self._lock, closing(self._connect()) as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS case_progress (
                    case_id TEXT PRIMARY KEY,
                    attempts INTEGER NOT NULL DEFAULT 0,
                    successes INTEGER NOT NULL DEFAULT 0,
                    confidence INTEGER NOT NULL DEFAULT 0,
                    preferred_alg_idx INTEGER NOT NULL DEFAULT 0,
                    custom_alg TEXT NOT NULL DEFAULT '',
                    notes TEXT NOT NULL DEFAULT '',
                    first_learned TEXT,
                    last_practiced TEXT,
                    updated_at TEXT NOT NULL
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS attempts_log (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    case_id TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    success INTEGER NOT NULL,
                    time_ms INTEGER,
                    auf TEXT NOT NULL DEFAULT '',
                    practice_day TEXT NOT NULL
                )
                """
            )
            conn.execute(
                "CREATE INDEX IF NOT EXISTS idx_attempts_case ON attempts_log(case_id, id DESC)"
            )
            conn.execute(
                "CREATE INDEX IF NOT EXISTS idx_attempts_day ON attempts_log(practice_day)"
            )
            conn.commit()

    def _ensure_row(self, conn: sqlite3.Connection, case_id: str, now_iso: str) -> None:
        conn.execute(
            """
            INSERT OR IGNORE INTO case_progress (
                case_id, attempts, successes, confidence, preferred_alg_idx,
                custom_alg, notes, first_learned, last_practiced, updated_at
            ) VALUES (?, 0, 0, 0, 0, '', '', NULL, NULL, ?)
            """,
            (case_id, now_iso),
        )

    def record_attempt(
        self,
        case_id: str,
        success: bool,
        time_ms: int | None = None,
        confidence: int | None = None,
        auf: str = "",
        now: datetime | None = None,
    ) -> dict:
        ref_now = now if now is not None else datetime.now(timezone.utc)
        now_iso = ref_now.isoformat()
        practice_day = ref_now.date().isoformat()
        clean_time: int | None = None
        if time_ms is not None:
            t_val = int(time_ms)
            if t_val < 0:
                raise ValueError("time_ms must be non-negative.")
            clean_time = t_val if t_val > 0 else None

        clean_conf: int | None = None
        if confidence is not None:
            c_val = int(confidence)
            if not (0 <= c_val <= 5):
                raise ValueError("confidence must be between 0 and 5.")
            clean_conf = c_val

        with self._lock, closing(self._connect()) as conn:
            self._ensure_row(conn, case_id, now_iso)
            conn.execute(
                """
                INSERT INTO attempts_log (case_id, created_at, success, time_ms, auf, practice_day)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (case_id, now_iso, 1 if success else 0, clean_time, str(auf or ""), practice_day),
            )
            row = conn.execute(
                "SELECT * FROM case_progress WHERE case_id = ?", (case_id,)
            ).fetchone()
            assert row is not None
            new_attempts = int(row["attempts"]) + 1
            new_successes = int(row["successes"]) + (1 if success else 0)
            new_conf = clean_conf if clean_conf is not None else int(row["confidence"])
            first_learned = row["first_learned"]
            if first_learned is None and (success or new_conf >= 3):
                first_learned = now_iso
            conn.execute(
                """
                UPDATE case_progress
                SET attempts = ?, successes = ?, confidence = ?,
                    first_learned = ?, last_practiced = ?, updated_at = ?
                WHERE case_id = ?
                """,
                (new_attempts, new_successes, new_conf, first_learned, now_iso, now_iso, case_id),
            )
            conn.commit()
        return self.get_case_progress(case_id)

    def update_case_prefs(
        self,
        case_id: str,
        confidence: int | None = None,
        preferred_alg_idx: int | None = None,
        custom_alg: str | None = None,
        notes: str | None = None,
    ) -> dict:
        now_iso = datetime.now(timezone.utc).isoformat()
        with self._lock, closing(self._connect()) as conn:
            self._ensure_row(conn, case_id, now_iso)
            row = conn.execute(
                "SELECT * FROM case_progress WHERE case_id = ?", (case_id,)
            ).fetchone()
            assert row is not None

            new_conf = int(row["confidence"])
            if confidence is not None:
                c_val = int(confidence)
                if not (0 <= c_val <= 5):
                    raise ValueError("confidence must be between 0 and 5.")
                new_conf = c_val

            new_idx = int(row["preferred_alg_idx"])
            if preferred_alg_idx is not None:
                i_val = int(preferred_alg_idx)
                if i_val < 0:
                    raise ValueError("preferred_alg_idx must be non-negative.")
                new_idx = i_val

            new_custom = row["custom_alg"] if custom_alg is None else str(custom_alg).strip()
            new_notes = row["notes"] if notes is None else str(notes)
            first_learned = row["first_learned"]
            if first_learned is None and new_conf >= 3:
                first_learned = now_iso

            conn.execute(
                """
                UPDATE case_progress
                SET confidence = ?, preferred_alg_idx = ?, custom_alg = ?,
                    notes = ?, first_learned = ?, updated_at = ?
                WHERE case_id = ?
                """,
                (new_conf, new_idx, new_custom, new_notes, first_learned, now_iso, case_id),
            )
            conn.commit()
        return self.get_case_progress(case_id)

    def get_case_progress(self, case_id: str) -> dict:
        with self._lock, closing(self._connect()) as conn:
            row = conn.execute(
                "SELECT * FROM case_progress WHERE case_id = ?", (case_id,)
            ).fetchone()
            if row is None:
                return _default_progress(case_id)
            t_rows = conn.execute(
                """
                SELECT time_ms FROM attempts_log
                WHERE case_id = ? AND time_ms IS NOT NULL
                ORDER BY id DESC LIMIT 20
                """,
                (case_id,),
            ).fetchall()
            recent_times = [int(r["time_ms"]) for r in t_rows]
            return _row_to_progress(row, recent_times)

    def get_all_progress(self) -> dict[str, dict]:
        with self._lock, closing(self._connect()) as conn:
            rows = conn.execute("SELECT * FROM case_progress").fetchall()
            t_rows = conn.execute(
                """
                SELECT case_id, time_ms FROM attempts_log
                WHERE time_ms IS NOT NULL
                ORDER BY id DESC
                """
            ).fetchall()
        times_by_case: dict[str, list[int]] = {}
        for tr in t_rows:
            cid = tr["case_id"]
            bucket = times_by_case.setdefault(cid, [])
            if len(bucket) < 20:
                bucket.append(int(tr["time_ms"]))
        return {
            row["case_id"]: _row_to_progress(row, times_by_case.get(row["case_id"], []))
            for row in rows
        }

    def compute_streak(self, today: date | None = None) -> int:
        ref_today = today if today is not None else datetime.now(timezone.utc).date()
        with self._lock, closing(self._connect()) as conn:
            rows = conn.execute(
                "SELECT DISTINCT practice_day FROM attempts_log ORDER BY practice_day DESC"
            ).fetchall()
        if not rows:
            return 0
        days: list[date] = []
        for r in rows:
            try:
                days.append(date.fromisoformat(r["practice_day"]))
            except ValueError:
                continue
        if not days:
            return 0
        day_set = set(days)
        if ref_today in day_set:
            cursor = ref_today
        elif (ref_today - timedelta(days=1)) in day_set:
            cursor = ref_today - timedelta(days=1)
        else:
            return 0
        streak = 0
        while cursor in day_set:
            streak += 1
            cursor -= timedelta(days=1)
        return streak

    def get_global_avg_ms(self) -> float | None:
        with self._lock, closing(self._connect()) as conn:
            row = conn.execute(
                "SELECT AVG(time_ms) AS avg_ms FROM attempts_log WHERE time_ms IS NOT NULL AND time_ms > 0"
            ).fetchone()
        if row is None or row["avg_ms"] is None:
            return None
        return float(row["avg_ms"])

    def get_dashboard(self, catalog: dict) -> dict:
        progress_map = self.get_all_progress()
        global_avg_ms = self.get_global_avg_ms()
        streak_days = self.compute_streak()

        counts = {"mastered": 0, "learning": 0, "weak": 0, "new": 0}
        total_attempts = 0
        total_successes = 0
        zbll_sets: dict[str, dict] = {}
        zbls_cats: dict[str, dict] = {}
        weak_candidates: list[dict] = []

        for case in catalog["cases"]:
            cid = case["id"]
            prog = progress_map.get(cid)
            metrics = compute_weakness(prog, global_avg_ms=global_avg_ms)
            status = metrics["status"]
            counts[status] += 1
            if prog:
                total_attempts += prog["attempts"]
                total_successes += prog["successes"]

            bucket_map = zbll_sets if case["type"] == "ZBLL" else zbls_cats
            gname = case["group"]
            bucket = bucket_map.setdefault(
                gname,
                {"group": gname, "total": 0, "mastered": 0, "learning": 0, "weak": 0, "new": 0},
            )
            bucket["total"] += 1
            bucket[status] += 1

            if prog and prog["attempts"] > 0:
                weak_candidates.append(
                    {
                        "id": cid,
                        "type": case["type"],
                        "group": gname,
                        "subgroup": case["subgroup"],
                        "name": case["name"],
                        "attempts": prog["attempts"],
                        "success_rate": metrics["success_rate"],
                        "avg_time_ms": metrics["avg_time_ms"],
                        "weakness_score": metrics["weakness_score"],
                        "status": status,
                        "last_practiced": prog["last_practiced"],
                    }
                )

        weak_candidates.sort(key=lambda item: (-item["weakness_score"], item["success_rate"]))
        total_cases = len(catalog["cases"])
        overall_accuracy = (
            round((total_successes / total_attempts) * 100.0, 1) if total_attempts > 0 else 0.0
        )

        zbll_order = [g["group"] for g in catalog["meta"]["zbll_groups"]]
        zbls_order = [g["group"] for g in catalog["meta"]["zbls_groups"]]

        return {
            "summary": {
                "total_cases": total_cases,
                "mastered": counts["mastered"],
                "learning": counts["learning"],
                "weak": counts["weak"],
                "new": counts["new"],
                "learned": counts["mastered"] + counts["learning"],
                "total_attempts": total_attempts,
                "overall_success_rate": overall_accuracy,
                "global_avg_ms": round(global_avg_ms, 1) if global_avg_ms is not None else None,
                "streak_days": streak_days,
            },
            "zbll_sets": [zbll_sets[g] for g in zbll_order if g in zbll_sets],
            "zbls_categories": [zbls_cats[g] for g in zbls_order if g in zbls_cats],
            "weak_cases": weak_candidates[:20],
        }


def _default_progress(case_id: str) -> dict:
    return {
        "case_id": case_id,
        "attempts": 0,
        "successes": 0,
        "confidence": 0,
        "preferred_alg_idx": 0,
        "custom_alg": "",
        "notes": "",
        "first_learned": None,
        "last_practiced": None,
        "recent_times": [],
        "avg_time_ms": None,
    }


def _row_to_progress(row: sqlite3.Row, recent_times: list[int]) -> dict:
    avg_ms = (sum(recent_times) / len(recent_times)) if recent_times else None
    return {
        "case_id": row["case_id"],
        "attempts": int(row["attempts"]),
        "successes": int(row["successes"]),
        "confidence": int(row["confidence"]),
        "preferred_alg_idx": int(row["preferred_alg_idx"]),
        "custom_alg": row["custom_alg"],
        "notes": row["notes"],
        "first_learned": row["first_learned"],
        "last_practiced": row["last_practiced"],
        "recent_times": recent_times,
        "avg_time_ms": round(avg_ms, 1) if avg_ms is not None else None,
    }
