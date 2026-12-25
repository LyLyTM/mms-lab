import random
import unittest
from fractions import Fraction

from mms.core import (
    arrangement_vertices,
    census_bounded,
    complement_count,
    conditional_probs,
    perturbed_spike,
    proportion,
    proportion_grouped,
    random_levels_min,
    spike,
    three_level_grid,
    two_level_below,
    two_level_min,
    two_level_proportion,
    two_level_vector,
    vertex_perturbation_min,
)


class TestSpike(unittest.TestCase):
    def test_spike_is_sharp_everywhere(self):
        for n in range(3, 31):
            for k in range(1, n):
                self.assertEqual(proportion_grouped(spike(n), k),
                                 Fraction(k, n))

    def test_spike_zero_sum(self):
        self.assertEqual(sum(spike(11)), 0)


class TestGrouped(unittest.TestCase):
    def test_grouped_matches_direct(self):
        rng = random.Random(5)
        for _ in range(200):
            n, k = 13, 4
            x = [Fraction(rng.randint(-3, 3)) for _ in range(n)]
            mean = sum(x) / n
            x = [v - mean for v in x]
            self.assertEqual(proportion_grouped(x, k), proportion(x, k))


class TestTwoLevel(unittest.TestCase):
    def test_closed_form_matches_vector(self):
        for n in range(4, 13):
            for k in range(1, n):
                for p in range(1, n):
                    self.assertEqual(
                        two_level_proportion(n, k, p),
                        proportion(two_level_vector(n, p), k),
                    )

    def test_boundary_counterexamples(self):
        # largest n with a two-level list below k/n, per k
        expected = {2: 5, 3: 10, 4: 13, 5: 16, 6: 19, 7: 22, 8: 25}
        for k, n_max in expected.items():
            below = two_level_below(k, 60)
            self.assertEqual(below[-1][0], n_max)
            # and 3*n_max <= 10k while the next n with 3n > 10k is clean
            self.assertLessEqual(3 * n_max, 10 * k)

    def test_no_two_level_below_above_threshold(self):
        for k in range(2, 11):
            for n in range(k + 1, 60):
                if 3 * n > 10 * k:
                    best, _ = two_level_min(n, k)
                    self.assertGreaterEqual(best, Fraction(k, n))

    def test_boundary_examples_exact(self):
        self.assertEqual(two_level_min(10, 3), (Fraction(7, 24), [7]))
        self.assertEqual(two_level_min(13, 4), (Fraction(42, 143), [10]))
        self.assertEqual(two_level_min(16, 5), (Fraction(33, 112), [13]))

    def test_unique_nonspike_equality_above_threshold(self):
        eq = [(n, k, p) for k in range(2, 9) for n in range(k + 1, 40)
              if 3 * n > 10 * k for p in range(2, n)
              if two_level_proportion(n, k, p) == Fraction(k, n)]
        self.assertEqual(eq, [(7, 2, 4)])


class TestCensus(unittest.TestCase):
    def test_census_no_violations_above_threshold(self):
        count, best, argmin, viol = census_bounded(11, 3, -2, 2)
        self.assertEqual(count, 69)
        self.assertEqual(best, Fraction(5, 11))
        self.assertEqual(viol, 0)

    def test_census_bounded_min_far_above_kn(self):
        # bounded integer lists cannot realise the spike ratio
        _, best, _, _ = census_bounded(10, 3, -2, 2)
        self.assertEqual(best, Fraction(1, 2))
        self.assertGreater(best, Fraction(3, 10))


class TestThreeLevel(unittest.TestCase):
    def test_grid_recovers_boundary_optimum(self):
        best, _ = three_level_grid(10, 3)
        self.assertEqual(best, Fraction(7, 24))

    def test_grid_never_below_above_threshold(self):
        best, _ = three_level_grid(11, 3)
        self.assertEqual(best, Fraction(3, 11))


class TestConditional(unittest.TestCase):
    def test_average_identity_and_monotonicity(self):
        rng = random.Random(3)
        for _ in range(100):
            n, k = 12, 4
            x = [Fraction(rng.randint(-5, 5)) for _ in range(n)]
            mean = sum(x) / n
            x = sorted((v - mean for v in x), reverse=True)
            conds = conditional_probs(x, k)
            self.assertEqual(sum(conds) / n, proportion(x, k))
            self.assertTrue(
                all(conds[i] >= conds[i + 1] for i in range(n - 1)))

    def test_spike_conditionals(self):
        conds = conditional_probs(spike(11), 3)
        self.assertEqual(conds[0], Fraction(1))
        self.assertTrue(all(c == Fraction(1, 5) for c in conds[1:]))


class TestAblations(unittest.TestCase):
    def test_complement_duality(self):
        for n, p, k in [(10, 7, 3), (11, 1, 3), (13, 10, 4)]:
            left, right = complement_count(two_level_vector(n, p), k)
            self.assertEqual(left, right)

    def test_strict_vs_nonneg(self):
        zero = [Fraction(0)] * 11
        self.assertEqual(proportion(zero, 3), Fraction(1))
        self.assertEqual(proportion(zero, 3, strict=True), Fraction(0))

    def test_shift_breaks_zero_sum(self):
        s = spike(11)
        down = [v - 4 for v in s]
        self.assertLess(proportion(down, 3), Fraction(3, 11))

    def test_perturbed_spike_plateau(self):
        self.assertEqual(proportion(perturbed_spike(11, Fraction(2)), 3),
                         Fraction(3, 11))
        self.assertGreater(proportion(perturbed_spike(11, Fraction(3)), 3),
                           Fraction(3, 11))


class TestVertex(unittest.TestCase):
    def test_vertices_exist_and_perturbation_min(self):
        self.assertEqual(len(arrangement_vertices(6, 3)), 40)
        best, _, nv = vertex_perturbation_min(6, 3)
        self.assertEqual(nv, 40)
        self.assertEqual(best, Fraction(1, 2))


class TestRandom(unittest.TestCase):
    def test_random_search_above_and_below(self):
        best_below, _ = random_levels_min(10, 3, 4000, seed=1)
        self.assertEqual(best_below, Fraction(7, 24))
        best_above, _ = random_levels_min(11, 3, 4000, seed=1)
        self.assertEqual(best_above, Fraction(3, 11))


if __name__ == "__main__":
    unittest.main()
