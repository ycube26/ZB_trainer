"""Full 3x3 mathematical verification of every ZBLL algorithm in data/zb_catalog.json."""

from __future__ import annotations

import unittest

from zb_engine.catalog import PROJECT_ROOT, load_catalog
from zb_engine.cube import BASE_MOVES as _BASE, ROT_Y as _ROT_Y, Cube as _Cube, apply_alg as _apply_alg


def _powers(move: _Cube) -> list[_Cube]:
    pows = [_Cube()]
    for _ in range(3):
        pows.append(pows[-1].compose(move))
    return pows


_U_POW = _powers(_BASE["U"])
_Y_POW = _powers(_ROT_Y)
_Y_INV = [p.inverse() for p in _Y_POW]

_COLL_BY_CO: dict[tuple[int, int, int, int], str] = {
    (0, 0, 0, 0): "PLL",
    (0, 0, 1, 2): "T",
    (0, 0, 2, 1): "U",
    (0, 1, 0, 2): "L",
    (1, 1, 2, 2): "Pi",
    (1, 2, 1, 2): "H",
    (0, 2, 2, 2): "Sune",
    (0, 1, 1, 1): "As",
}


def _zbll_canonical_sig(
    setup: _Cube,
) -> tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]]:
    best = None
    for k in range(4):
        yk = _Y_INV[k].compose(setup).compose(_Y_POW[k])
        for a in range(4):
            ua = _U_POW[a].compose(yk)
            for b in range(4):
                s = ua.compose(_U_POW[b])
                sig = (s.cp[:4], s.co[:4], s.ep[:4])
                if best is None or sig < best:
                    best = sig
    assert best is not None
    return best


class TestZBLLValidity(unittest.TestCase):
    def test_all_zbll_algorithms_valid_and_consistent(self):
        catalog = load_catalog(PROJECT_ROOT)
        zbll_cases = [c for c in catalog["cases"] if c["type"] == "ZBLL"]
        self.assertEqual(len(zbll_cases), 493)

        distinct_states: dict[
            tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]], str
        ] = {}
        total_algs = 0

        for case in zbll_cases:
            sigs = set()
            for alg in case["algorithms"]:
                total_algs += 1
                setup = _apply_alg(alg).inverse()
                self.assertEqual(
                    setup.cp[4:],
                    (4, 5, 6, 7),
                    f"{case['id']} breaks F2L corner permutation: {alg}",
                )
                self.assertEqual(
                    setup.co[4:],
                    (0, 0, 0, 0),
                    f"{case['id']} breaks F2L corner orientation: {alg}",
                )
                self.assertEqual(
                    setup.ep[4:],
                    tuple(range(4, 12)),
                    f"{case['id']} breaks F2L edge permutation: {alg}",
                )
                self.assertEqual(
                    setup.eo[4:],
                    (0,) * 8,
                    f"{case['id']} breaks F2L edge orientation: {alg}",
                )
                self.assertEqual(
                    setup.eo[:4],
                    (0, 0, 0, 0),
                    f"{case['id']} breaks U-layer edge orientation: {alg}",
                )
                co = setup.co[:4]
                rot_min = min(co[k:] + co[:k] for k in range(4))
                self.assertEqual(
                    _COLL_BY_CO.get(rot_min),
                    case["group"],
                    f"{case['id']} COLL mismatch (got {rot_min}): {alg}",
                )
                sig = _zbll_canonical_sig(setup)
                self.assertNotEqual(
                    sig,
                    _zbll_canonical_sig(_Cube()),
                    f"{case['id']} is the trivial solved identity: {alg}",
                )
                sigs.add(sig)

            self.assertEqual(
                len(sigs),
                1,
                f"{case['id']} has inconsistent alternative algorithms: {case['algorithms']}",
            )
            only_sig = next(iter(sigs))
            self.assertNotIn(
                only_sig,
                distinct_states,
                f"Duplicate ZBLL state between {distinct_states.get(only_sig)} and {case['id']}",
            )
            distinct_states[only_sig] = case["id"]

        self.assertEqual(len(distinct_states), 493)
        self.assertEqual(total_algs, 1018)


if __name__ == "__main__":
    unittest.main()
