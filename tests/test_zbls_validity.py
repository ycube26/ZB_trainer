"""Full 3x3 mathematical verification of every ZBLS algorithm in data/zb_catalog.json."""

from __future__ import annotations

import unittest
from collections import defaultdict

from zb_engine.catalog import PROJECT_ROOT, load_catalog
from zb_engine.cube import BASE_MOVES as _BASE, Cube as _Cube, apply_alg as _apply_alg

_U1 = _BASE["U"]


def _is_three_f2l_solved(setup: _Cube) -> bool:
    return (
        all(setup.cp[i] == i and setup.co[i] == 0 for i in (5, 6, 7))
        and all(setup.ep[i] == i and setup.eo[i] == 0 for i in (4, 5, 6, 7, 9, 10, 11))
    )


def _pair_sig(setup: _Cube) -> tuple[int, int, int, int]:
    best = None
    cur = setup
    for _ in range(4):
        cs = cur.cp.index(4)
        es = cur.ep.index(8)
        sig = (cs, cur.co[cs], es, cur.eo[es])
        if best is None or sig < best:
            best = sig
        cur = cur.compose(_U1)
    assert best is not None
    return best


def _full_zbls_sig(setup: _Cube) -> tuple[int, int, int, int, tuple[int, ...]]:
    best = None
    cur = setup
    for _ in range(4):
        cs = cur.cp.index(4)
        es = cur.ep.index(8)
        sig = (cs, cur.co[cs], es, cur.eo[es], cur.eo[:4])
        if best is None or sig < best:
            best = sig
        cur = cur.compose(_U1)
    assert best is not None
    return best


class TestZBLSValidity(unittest.TestCase):
    def test_all_zbls_algorithms_valid_and_consistent(self):
        catalog = load_catalog(PROJECT_ROOT)
        zbls_cases = [c for c in catalog["cases"] if c["type"] == "ZBLS"]
        self.assertEqual(len(zbls_cases), 305)

        by_case_num: dict[int, set[tuple[int, int, int, int]]] = defaultdict(set)
        distinct_states: dict[tuple[int, int, int, int, tuple[int, ...]], str] = {}

        for case in zbls_cases:
            sigs = set()
            for alg in case["algorithms"]:
                setup = _apply_alg(alg).inverse()
                self.assertTrue(
                    _is_three_f2l_solved(setup),
                    f"{case['id']} breaks non-FR F2L: {alg}",
                )
                by_case_num[case["subcase"]].add(_pair_sig(setup))
                sigs.add(_full_zbls_sig(setup))
            self.assertEqual(
                len(sigs),
                1,
                f"{case['id']} has inconsistent alternative algorithms: {case['algorithms']}",
            )
            only_sig = next(iter(sigs))
            self.assertNotIn(
                only_sig,
                distinct_states,
                f"Duplicate ZBLS state between {distinct_states.get(only_sig)} and {case['id']}",
            )
            distinct_states[only_sig] = case["id"]

        for cnum, psigs in sorted(by_case_num.items()):
            self.assertEqual(
                len(psigs),
                1,
                f"F2L Case {cnum} mixes multiple pair states: {psigs}",
            )
        self.assertEqual(len(distinct_states), 305)


if __name__ == "__main__":
    unittest.main()
