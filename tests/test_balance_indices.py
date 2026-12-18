"""Check the public balance example and prove its visible cases reject plausible faults."""
from itertools import product
from pathlib import Path
import runpy
import unittest


example = runpy.run_path(str(Path(__file__).resolve().parents[1] / "docs/examples/balance_indices.py"))
solve = example["solve"]
check = example["check_balance_indices"]


class BalanceIndexTests(unittest.TestCase):
    def test_visible_check_distinguishes_values_offsets_and_incomplete_results(self):
        check(solve)
        for faulty in (
            lambda xs: [xs[i] for i in solve(xs)],
            lambda xs: [i + 1 for i in solve(xs)],
            lambda xs: solve(xs)[:1],
            lambda xs: [],
            lambda xs: [True] if xs == [2, 9, 2] else solve(xs),
        ):
            with self.subTest(faulty=faulty), self.assertRaises(AssertionError):
                check(faulty)

    def test_all_short_signed_lists_against_slice_sums(self):
        for size in range(7):
            for values in product(range(-2, 3), repeat=size):
                xs = list(values)
                expected = [i for i in range(size) if sum(values[:i]) == sum(values[i + 1:])]
                self.assertEqual(solve(xs), expected, values)
                self.assertEqual(tuple(xs), values)

    def test_invalid_elements_raise_without_changing_the_input(self):
        for value in (True, False, None, 1.0, "2"):
            xs = [2, value, 2]
            with self.subTest(value=value), self.assertRaises(ValueError):
                solve(xs)
            self.assertEqual(xs, [2, value, 2])
