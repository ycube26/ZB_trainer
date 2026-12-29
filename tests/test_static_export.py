"""Tests for the static GitHub Pages export and JS/Python engine parity."""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

from zb_engine import (
    PROJECT_ROOT,
    compute_weakness,
    export_static_site,
    extract_stickers,
    invert_algorithm,
    load_catalog,
    setup_state,
)

_JSC_PATH = Path("/System/Library/Frameworks/JavaScriptCore.framework/Versions/Current/Helpers/jsc")
_NODE_PATH = shutil.which("node")


def _js_runtime() -> tuple[str, str] | None:
    if _NODE_PATH:
        return ("node", _NODE_PATH)
    if _JSC_PATH.is_file():
        return ("jsc", str(_JSC_PATH))
    return None


class TestStaticExport(unittest.TestCase):
    def test_export_static_site_bundle_hygiene(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "dist"
            info = export_static_site(output_dir=out, project_root=PROJECT_ROOT)
            self.assertEqual(info["cases"], 798)
            self.assertGreater(info["bytes"], 100_000)
            self.assertLess(info["bytes"], 1_000_000)

            self.assertTrue((out / "index.html").is_file())
            self.assertTrue((out / ".nojekyll").is_file())
            self.assertTrue((out / "data" / "zb_catalog.json").is_file())
            for fn in ("styles.css", "cube_svg.js", "static_api.js", "app.js"):
                self.assertTrue((out / "static" / fn).is_file(), fn)

            # No Python sources, third-party images/, doc/, scripts/, or tests/ leaked into the bundle.
            all_files = [p for p in out.rglob("*") if p.is_file()]
            self.assertFalse([p for p in all_files if p.suffix == ".py"])
            self.assertFalse((out / "images").exists())
            self.assertFalse((out / "doc").exists())
            self.assertFalse((out / "scripts").exists())
            self.assertFalse((out / "tests").exists())

            # Subpath-safe relative URLs only.
            html = (out / "index.html").read_text(encoding="utf-8")
            self.assertNotIn('href="/static/', html)
            self.assertNotIn('src="/static/', html)
            self.assertNotIn('src="/images/', html)
            self.assertIn("window.ZB_STATIC_MODE = true;", html)
            self.assertIn('src="static/cube_svg.js"', html)
            self.assertIn('src="static/static_api.js"', html)
            self.assertIn("static-storage-panel", html)

            # Every $('...') lookup in app.js must exist as id="..." in index.html.
            app_js = (out / "static" / "app.js").read_text(encoding="utf-8")
            js_ids = set(re.findall(r'\$\("([^"]+)"\)', app_js))
            html_ids = set(re.findall(r'id="([^"]+)"', html))
            missing = js_ids - html_ids
            self.assertEqual(missing, set(), f"Missing DOM IDs in index.html: {missing}")

            # Catalog has zero image path references.
            cat = json.loads((out / "data" / "zb_catalog.json").read_text(encoding="utf-8"))
            self.assertEqual(len(cat["cases"]), 798)
            for case in cat["cases"]:
                self.assertNotIn("image", case, case["id"])

    @unittest.skipUnless(_js_runtime() is not None, "Neither Node.js nor JavaScriptCore (jsc) is available")
    def test_cube_svg_js_parity_all_cases(self):
        rt = _js_runtime()
        assert rt is not None
        rt_kind, rt_bin = rt
        catalog = load_catalog(PROJECT_ROOT)
        fixtures = [
            {
                "id": case["id"],
                "type": case["type"],
                "alg": case["algorithms"][0],
                "expected": extract_stickers(setup_state(case["algorithms"][0]), case["type"]),
            }
            for case in catalog["cases"]
        ]
        cube_svg_path = PROJECT_ROOT / "zb_web" / "static" / "cube_svg.js"
        with tempfile.TemporaryDirectory() as tmp:
            data_path = Path(tmp) / "cases.json"
            data_path.write_text(json.dumps(fixtures), encoding="utf-8")
            script_path = Path(tmp) / "check_svg.js"
            if rt_kind == "node":
                preamble = (
                    f'const fs = require("fs");\n'
                    f'const vm = require("vm");\n'
                    f'vm.runInThisContext(fs.readFileSync({json.dumps(str(cube_svg_path))}, "utf8"));\n'
                    f'const cases = JSON.parse(fs.readFileSync({json.dumps(str(data_path))}, "utf8"));\n'
                    f'const log = console.log;\n'
                )
            else:
                preamble = (
                    f'load({json.dumps(str(cube_svg_path))});\n'
                    f'const cases = JSON.parse(readFile({json.dumps(str(data_path))}));\n'
                    f'const log = print;\n'
                )
            script_path.write_text(
                preamble
                + """
                for (const item of cases) {
                  const got = ZBCubeSVG.extractStickers(ZBCubeSVG.setupState(item.alg), item.type);
                  if (JSON.stringify(got) !== JSON.stringify(item.expected)) {
                    throw new Error("Sticker mismatch for " + item.id + ": got=" + JSON.stringify(got) + " expected=" + JSON.stringify(item.expected));
                  }
                  const svg = ZBCubeSVG.renderCaseSvg(item.type, item.alg);
                  if (!svg.startsWith('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 160">') || !svg.endsWith("</svg>")) {
                    throw new Error("Invalid SVG wrapper for " + item.id);
                  }
                  if (svg.includes("undefined") || svg.includes("NaN")) {
                    throw new Error("Corrupt SVG content for " + item.id);
                  }
                }
                log("CUBE_SVG_PARITY_OK:" + cases.length);
                """,
                encoding="utf-8",
            )
            res = subprocess.run([rt_bin, str(script_path)], capture_output=True, text=True, check=False)
            self.assertEqual(res.returncode, 0, f"{rt_kind} failed:\nSTDOUT: {res.stdout}\nSTDERR: {res.stderr}")
            self.assertIn("CUBE_SVG_PARITY_OK:798", res.stdout)

    @unittest.skipUnless(_js_runtime() is not None, "Neither Node.js nor JavaScriptCore (jsc) is available")
    def test_static_api_js_parity_with_python(self):
        rt = _js_runtime()
        assert rt is not None
        rt_kind, rt_bin = rt
        catalog = load_catalog(PROJECT_ROOT)
        alg_pairs = [
            (alg, invert_algorithm(alg))
            for case in catalog["cases"]
            for alg in case["algorithms"]
        ]
        # Extra notation edge cases.
        for edge in (
            "R3",
            "R3'",
            "(R U' R' U)x2",
            "(U2) R' F2 r U r' F R2 U R' (Fat sune)",
            "R U' L' U R' U' L / r",
            "\u200c[U2]\xa0r\u2019 D\u2019 F r",
            "M U M'",
        ):
            alg_pairs.append((edge, invert_algorithm(edge)))

        now = datetime(2026, 12, 23, 12, 0, 0, tzinfo=timezone.utc)
        fixtures = [
            ("new", None, 2500.0),
            (
                "weak",
                {
                    "attempts": 5,
                    "successes": 2,
                    "confidence": 1,
                    "recent_times": [4000, 3800, 4200, 3900, 4100],
                    "last_practiced": (now - timedelta(days=5)).isoformat(),
                },
                2500.0,
            ),
            (
                "mastered",
                {
                    "attempts": 10,
                    "successes": 10,
                    "confidence": 5,
                    "recent_times": [1500, 1520, 1480, 1500],
                    "last_practiced": now.isoformat(),
                },
                2500.0,
            ),
        ]
        weakness_expected = [
            (label, prog, gavg, compute_weakness(prog, gavg, now=now))
            for label, prog, gavg in fixtures
        ]

        static_api_path = PROJECT_ROOT / "zb_web" / "static" / "static_api.js"
        payload = {
            "catalog": catalog,
            "alg_pairs": alg_pairs,
            "now_iso": now.isoformat(),
            "weakness_expected": weakness_expected,
        }

        with tempfile.TemporaryDirectory() as tmp:
            data_path = Path(tmp) / "input.json"
            data_path.write_text(json.dumps(payload), encoding="utf-8")
            script_path = Path(tmp) / "check.js"
            if rt_kind == "node":
                preamble = (
                    f'const fs = require("fs");\n'
                    f'const vm = require("vm");\n'
                    f'vm.runInThisContext(fs.readFileSync({json.dumps(str(static_api_path))}, "utf8"));\n'
                    f'const input = JSON.parse(fs.readFileSync({json.dumps(str(data_path))}, "utf8"));\n'
                )
                epilogue = (
                    '  console.log("JS_PARITY_OK");\n'
                    '})().catch((e) => { console.error(e); process.exitCode = 1; });\n'
                )
            else:
                preamble = (
                    f'load({json.dumps(str(static_api_path))});\n'
                    f'const input = JSON.parse(readFile({json.dumps(str(data_path))}));\n'
                    f'let done = false;\n'
                    f'let failure = null;\n'
                )
                epilogue = (
                    '  print("JS_PARITY_OK");\n'
                    '  done = true;\n'
                    '})().catch((e) => { failure = e; done = true; });\n'
                    'while (!done) { drainMicrotasks(); }\n'
                    'if (failure) throw failure;\n'
                )
            script_path.write_text(
                preamble
                + """
                const api = ZBStaticAPI;
                const intr = api._internals;
                intr.setCatalog(input.catalog);

                // 1) Algorithm inverter parity across all 1,384 algorithms + edge cases.
                for (const [alg, expected] of input.alg_pairs) {
                  const got = intr.invertAlgorithm(alg);
                  if (got !== expected) {
                    throw new Error("Invert mismatch for " + alg + ": got=" + got + " expected=" + expected);
                  }
                }

                // Invalid token throws.
                let threw = false;
                try { intr.invertAlgorithm("R Q U'"); } catch (_e) { threw = true; }
                if (!threw) throw new Error("Expected invalid token to throw");

                // 2) Weakness scorer parity.
                const now = new Date(input.now_iso);
                for (const [label, prog, gavg, expected] of input.weakness_expected) {
                  const got = intr.computeWeakness(prog, gavg, now);
                  if (JSON.stringify(got) !== JSON.stringify(expected)) {
                    throw new Error("Weakness mismatch (" + label + "): got=" + JSON.stringify(got) + " expected=" + JSON.stringify(expected));
                  }
                }

                // 3) API routes + export/reset/import round-trip.
                (async () => {
                  const h = await api.handle("/api/health");
                  if (h.total_cases !== 798) throw new Error("health mismatch");

                  const pll = await api.handle("/api/catalog?type=ZBLL&group=PLL");
                  if (pll.cases.length !== 21) throw new Error("PLL count mismatch: " + pll.cases.length);

                  const sb = await api.handle("/api/catalog?type=ZBLS&group=Slot+Both");
                  if (sb.cases.length !== 17) throw new Error("Slot Both mismatch: " + sb.cases.length);

                  const nxt = await api.handle("/api/drill/next", {
                    method: "POST",
                    body: JSON.stringify({ case_id: "ZBLL:PLL:PLL1:1", random_auf: false }),
                  });
                  if (nxt.case.id !== "ZBLL:PLL:PLL1:1") throw new Error("drill/next mismatch");

                  const att = await api.handle("/api/attempts", {
                    method: "POST",
                    body: JSON.stringify({ case_id: "ZBLL:PLL:PLL1:1", success: true, time_ms: 1450 }),
                  });
                  if (att.case.progress.attempts !== 1) throw new Error("attempt not recorded");

                  const pref = await api.handle("/api/cases/prefs", {
                    method: "POST",
                    body: JSON.stringify({ case_id: "ZBLL:PLL:PLL1:1", confidence: 4, notes: "bar on back" }),
                  });
                  if (pref.case.progress.notes !== "bar on back" || pref.case.metrics.status !== "mastered") {
                    throw new Error("prefs mismatch");
                  }

                  const dash = await api.handle("/api/dashboard");
                  if (dash.summary.total_attempts !== 1 || dash.summary.streak_days !== 1) {
                    throw new Error("dashboard mismatch: " + JSON.stringify(dash.summary));
                  }

                  const backup = api.exportData();
                  api.resetData();
                  const dash0 = await api.handle("/api/dashboard");
                  if (dash0.summary.total_attempts !== 0) throw new Error("reset failed");

                  const imp = api.importData(backup);
                  if (imp.imported_cases !== 1) throw new Error("import count mismatch");
                  const dash1 = await api.handle("/api/dashboard");
                  if (dash1.summary.total_attempts !== 1) throw new Error("import restore failed");
                """
                + epilogue,
                encoding="utf-8",
            )
            res = subprocess.run(
                [rt_bin, str(script_path)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(res.returncode, 0, f"{rt_kind} failed:\nSTDOUT: {res.stdout}\nSTDERR: {res.stderr}")
            self.assertIn("JS_PARITY_OK", res.stdout)


if __name__ == "__main__":
    unittest.main()
