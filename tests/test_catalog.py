import unittest

from zb_engine.catalog import PROJECT_ROOT, build_catalog, load_catalog


class TestCatalog(unittest.TestCase):
    def test_catalog_counts_and_assets(self):
        catalog = build_catalog(PROJECT_ROOT, write_json=False)
        counts = catalog["meta"]["counts"]
        self.assertEqual(counts["total"], 798)
        self.assertEqual(counts["zbll"], 493)
        self.assertEqual(counts["zbls"], 305)
        self.assertEqual(counts["zbll_algs"], 1018)
        self.assertEqual(counts["zbls_algs"], 366)

        sune_cases = [c for c in catalog["cases"] if c["group"] == "Sune"]
        s1_cases = [c for c in sune_cases if c["subgroup_code"] == "S1"]
        self.assertEqual(len(sune_cases), 72)
        self.assertEqual(len(s1_cases), 12)
        self.assertIn("ZBLL:Sune:S1:12", {c["id"] for c in s1_cases})

        all_ids = {c["id"] for c in catalog["cases"]}
        self.assertIn("ZBLS:SlotBoth:41:FLB", all_ids)
        self.assertIn("ZBLS:SlotBoth:41:F", all_ids)
        self.assertIn("ZBLS:SlotBoth:42:LR", all_ids)
        self.assertIn("ZBLS:SlotBoth:42:LB", all_ids)
        self.assertIn("ZBLS:SlotBoth:42:Dot", all_ids)

        by_id = {c["id"]: c for c in catalog["cases"]}
        pll_cases = [c for c in catalog["cases"] if c["group"] == "PLL"]
        self.assertEqual(len(pll_cases), 21)
        self.assertEqual(by_id["ZBLL:PLL:PLL1:1"]["name"], "PLL1 — Ua")
        self.assertEqual(by_id["ZBLL:PLL:PLL1:1"]["label"], "Ua")
        self.assertEqual(by_id["ZBLL:PLL:PLL3:1"]["name"], "PLL3 — T")
        self.assertEqual(by_id["ZBLL:PLL:PLL3:1"]["label"], "T")
        self.assertEqual(len([c for c in pll_cases if c["subgroup_code"] == "PLL3"]), 10)
        self.assertEqual(by_id["ZBLL:PLL:PLL3:10"]["name"], "PLL3 — Gd")
        self.assertEqual(by_id["ZBLL:PLL:PLL3:10"]["label"], "Gd")

        ids = [c["id"] for c in catalog["cases"]]
        self.assertEqual(len(ids), len(set(ids)))

        for case in catalog["cases"]:
            self.assertTrue(case["algorithms"], case["id"])
            self.assertNotIn("image", case, case["id"])
            for alg in case["algorithms"]:
                self.assertNotIn("\u200c", alg, case["id"])
                self.assertNotIn("\xa0", alg, case["id"])
                self.assertNotIn("\u2019", alg, case["id"])

        loaded = load_catalog(PROJECT_ROOT)
        self.assertEqual(loaded["meta"]["counts"], counts)


if __name__ == "__main__":
    unittest.main()
