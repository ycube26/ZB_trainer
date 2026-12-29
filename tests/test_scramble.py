import unittest

from zb_engine.catalog import PROJECT_ROOT, load_catalog
from zb_engine.scramble import (
    AlgParseError,
    generate_setup_scramble,
    invert_algorithm,
    parse_algorithm,
)


class TestScramble(unittest.TestCase):
    def test_all_catalog_algorithms_parse_and_invert(self):
        catalog = load_catalog(PROJECT_ROOT)
        total_algs = 0
        for case in catalog["cases"]:
            for alg in case["algorithms"]:
                total_algs += 1
                inv = invert_algorithm(alg)
                self.assertTrue(isinstance(inv, str))
                setup = generate_setup_scramble(alg, random_auf=False)
                self.assertEqual(setup["setup"], inv)
        self.assertEqual(total_algs, 1384)

    def test_notation_edge_cases(self):
        # Triple turn R3 == R' -> inverse is R; R3' == R -> inverse is R'
        self.assertEqual(invert_algorithm("R3"), "R")
        self.assertEqual(invert_algorithm("R3'"), "R'")

        # Repeat groups (R U' R' U)x2
        self.assertEqual(invert_algorithm("(R U' R' U)x2"), "U' R U R' U' R U R'")

        # Prose parenthetical note dropped
        self.assertEqual(
            invert_algorithm("(U2) R' F2 r U r' F R2 U R' (Fat sune)"),
            "R U' R2 F' r U' r' F2 R U2",
        )

        # Trailing alternative after '/' stripped
        self.assertEqual(invert_algorithm("R U' L' U R' U' L / r"), "L' U R U' L U R'")

        # Bracket AUF hint included vs excluded
        self.assertEqual(invert_algorithm("[U'] R U R'", include_auf_hint=True), "R U' R' U")
        self.assertEqual(invert_algorithm("[U'] R U R'", include_auf_hint=False), "R U' R'")

        # Smart quote, non-breaking space, zero-width non-joiner
        self.assertEqual(
            invert_algorithm("\u200c[U2]\xa0r\u2019 D\u2019 F r"),
            "r' F' D r U2",
        )

        # Slice move M
        self.assertEqual(invert_algorithm("M U M'"), "M U' M'")

        # Invalid token raises AlgParseError
        with self.assertRaises(AlgParseError):
            invert_algorithm("R Q U'")

    def test_random_auf_reproducible_and_cancels(self):
        s1 = generate_setup_scramble("R U R'", random_auf=True, seed=1)
        s2 = generate_setup_scramble("R U R'", random_auf=True, seed=1)
        self.assertEqual(s1, s2)
        # Ensure setup with AUF still parses cleanly
        parse_algorithm(s1["setup"])


if __name__ == "__main__":
    unittest.main()
