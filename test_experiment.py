"""Sanity checks. Run with: python -m unittest -v"""
import unittest

import matplotlib
matplotlib.use("Agg")
import numpy as np
import pandas as pd

from experiment import *


class Checks(unittest.TestCase):
    def test_inputs_look_the_same_before_and_after(self):
        rng = np.random.default_rng(0)
        a, _ = month(rng, 1, 4000)
        b, _ = month(rng, 12, 4000)
        self.assertLess(ks_2samp(a[:, 0], b[:, 0]).statistic, 0.05)

    def test_run_gives_a_finite_table(self):
        table, _ = run()
        self.assertGreater(len(table), 0)
        numbers = table.select_dtypes("number").to_numpy(dtype=float)
        self.assertTrue(np.isfinite(numbers).all())


if __name__ == "__main__":
    unittest.main()
