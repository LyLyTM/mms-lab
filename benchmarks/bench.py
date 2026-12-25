"""Benchmark tables for mms-lab.  Run: python3 -m benchmarks.bench"""

import random
import time
from fractions import Fraction

from mms.core import (
    census_bounded,
    complement_count,
    conditional_probs,
    perturbed_spike,
    proportion,
    random_levels_min,
    spike,
    three_level_grid,
    two_level_below,
    two_level_min,
    two_level_proportion,
    two_level_vector,
    vertex_perturbation_min,
)


def table1_spike():
    print("## 1. Spike family: proportion exactly k/n (sharpness)")
    for n, k in [(7, 2), (10, 3), (11, 3), (13, 4), (20, 5), (30, 7)]:
        print(f"n={n} k={k} prop={proportion(spike(n), k)} k/n={Fraction(k, n)}")


def table2_two_level_below():
    print("\n## 2. Two-level lists below k/n (threshold 3n > 10k is sharp)")
    for k in range(2, 9):
        below = two_level_below(k, 60)
        n_max, best, ps = below[-1]
        print(f"k={k} 10k/3={Fraction(10 * k, 3)} largest n below: {n_max} "
              f"prop={best} p={ps} k/n={Fraction(k, n_max)}; "
              f"all n below: {[n for n, _, _ in below]}")


def table3_two_level_above():
    print("\n## 3. Two-level minimum at/above threshold")
    for n, k in [(7, 2), (11, 3), (14, 4), (17, 5), (20, 6), (23, 7), (34, 10)]:
        best, ps = two_level_min(n, k)
        print(f"n={n} k={k} 3n-10k={3 * n - 10 * k} min={best} p={ps} "
              f"k/n={Fraction(k, n)}")
    # the unique non-spike two-level equality case above threshold, k<=8, n<40
    eq = [(n, k, p) for k in range(2, 9) for n in range(k + 1, 40)
          if 3 * n > 10 * k for p in range(2, n)
          if two_level_proportion(n, k, p) == Fraction(k, n)]
    print("non-spike two-level equality cases (k<=8, n<40, 3n>10k):", eq)


def table4_census():
    print("\n## 4. Census of bounded integer lists (sorted, sum 0)")
    for n, k, lo, hi in [(7, 2, -2, 2), (8, 3, -2, 2), (10, 3, -2, 2),
                         (11, 3, -2, 2), (12, 3, -2, 2), (11, 4, -2, 2),
                         (9, 3, -3, 3), (11, 3, -3, 3)]:
        count, best, argmin, viol = census_bounded(n, k, lo, hi)
        print(f"n={n} k={k} [{lo},{hi}] lists={count} min={best} "
              f"argmin={argmin} k/n={Fraction(k, n)} violations={viol}")


def table5_three_level():
    print("\n## 5. Three-level rational grid (step 1/20)")
    for n, k in [(10, 3), (11, 3), (13, 4), (14, 4)]:
        best, arg = three_level_grid(n, k)
        a, b, c, t, w = arg
        print(f"n={n} k={k} best={best} k/n={Fraction(k, n)} "
              f"counts=({a},{b},{c}) t={t} w={w}")


def table6_conditional():
    print("\n## 6. Conditional success probabilities by position")
    for x, k, label in [(spike(11), 3, "spike n=11 k=3"),
                        (two_level_vector(10, 7), 3, "two-level n=10 p=7 k=3"),
                        (two_level_vector(7, 4), 2, "two-level n=7 p=4 k=2")]:
        conds = conditional_probs(x, k)
        print(f"{label}: conds={conds} avg={sum(conds) / len(conds)} "
              f"prop={proportion(x, k)}")
    # monotonicity + average identity on seeded random lists
    rng = random.Random(3)
    bad = 0
    trials = 300
    for _ in range(trials):
        n, k = 12, 4
        x = [Fraction(rng.randint(-5, 5)) for _ in range(n)]
        mean = sum(x) / n
        x = sorted((v - mean for v in x), reverse=True)
        conds = conditional_probs(x, k)
        if any(conds[i] < conds[i + 1] for i in range(n - 1)):
            bad += 1
        assert sum(conds) / n == proportion(x, k)
    print(f"monotonicity violations in {trials} random lists: {bad}; "
          "average identity held in all")


def table7_ablations():
    print("\n## 7. Complement duality and ablations")
    x = two_level_vector(10, 7)
    print("complement counts n=10 k=3:", complement_count(x, 3))
    zero = [Fraction(0)] * 11
    print(f"all-zero list: >=0 prop={proportion(zero, 3)} "
          f">0 prop={proportion(zero, 3, strict=True)}")
    s = spike(11)
    print(f"spike strict >0 prop={proportion(s, 3, strict=True)} "
          f">=0 prop={proportion(s, 3)}")
    for eps in [Fraction(-4), Fraction(-1, 10), Fraction(0), Fraction(1, 10)]:
        shifted = [v + eps for v in s]
        print(f"spike shifted by {eps} (sum={sum(shifted)}): "
              f"prop={proportion(shifted, 3)}")
    for eps in [Fraction(1, 10), Fraction(1), Fraction(2), Fraction(5, 2),
                Fraction(3)]:
        print(f"perturbed spike eps={eps}: "
              f"prop={proportion(perturbed_spike(11, eps), 3)}")


def table8_vertex():
    print("\n## 8. Arrangement vertices + exact perturbation search")
    for n, k in [(6, 3), (7, 2)]:
        best, arg, nv = vertex_perturbation_min(n, k)
        print(f"n={n} k={k} vertices={nv} perturbed min={best} "
              f"k/n={Fraction(k, n)}")


def table9_random():
    print("\n## 9. Seeded random-level search (exact centring)")
    for n, k in [(10, 3), (11, 3), (13, 4), (14, 4), (16, 5), (17, 5)]:
        best, arg = random_levels_min(n, k, 4000, seed=1)
        print(f"n={n} k={k} 3n-10k={3 * n - 10 * k} best={best} "
              f"k/n={Fraction(k, n)} argmin={arg}")


def table10_gap():
    print("\n## 10. Gap at the largest n with a two-level counterexample")
    for k in range(3, 16):
        n, best, ps = two_level_below(k, 80)[-1]
        print(f"k={k} n={n} min={best} p={ps} k/n={Fraction(k, n)} "
              f"ratio min/(k/n)={best / Fraction(k, n)} "
              f"~{float(best / Fraction(k, n)):.4f}")


def main():
    start = time.time()
    table1_spike()
    table2_two_level_below()
    table3_two_level_above()
    table4_census()
    table5_three_level()
    table6_conditional()
    table7_ablations()
    table8_vertex()
    table9_random()
    table10_gap()
    print(f"\ntotal {time.time() - start:.1f}s")


if __name__ == "__main__":
    main()
