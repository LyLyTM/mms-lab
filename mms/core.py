"""Exact laboratory for the Manickam-Miklos-Singhi (MMS) problem.

Given a zero-sum list x of length n, what proportion of its k-subsets
have nonnegative sum?  The abstract of arXiv:2612.40513 (Shiao Liu,
submitted 24 Dec 2026) reports that the minimum proportion is k/n
whenever 3n > 10k, and that the constant is sharp already for
triples.  This module only uses that abstract-level statement; it
does not reproduce the paper's proof, its seven-sum bounds, or its
finite checks.

Everything here is exact: counts are integers and proportions are
fractions.Fraction.  Standard library only.
"""

from fractions import Fraction
from itertools import combinations
from math import comb
import random


def count_nonneg(x, k, strict=False):
    """Number of k-subsets of x with sum >= 0 (or > 0 if strict)."""
    total = 0
    for subset in combinations(range(len(x)), k):
        s = sum(x[i] for i in subset)
        if s > 0 or (s == 0 and not strict):
            total += 1
    return total


def proportion(x, k, strict=False):
    """Exact proportion of k-subsets with nonnegative (or positive) sum."""
    return Fraction(count_nonneg(x, k, strict=strict), comb(len(x), k))


def proportion_grouped(x, k):
    """Same proportion, counting by equal-value groups.

    With few distinct values this replaces C(n, k) subset sums by a
    product over groups: choose j_i from group i, weight prod C(m_i,
    j_i), sign of sum j_i * v_i.
    """
    groups = {}
    for v in x:
        groups[v] = groups.get(v, 0) + 1
    items = list(groups.items())
    good = 0

    def rec(idx, chosen, s, ways):
        nonlocal good
        if idx == len(items):
            if chosen == k and s >= 0:
                good += ways
            return
        v, m = items[idx]
        for j in range(0, min(m, k - chosen) + 1):
            rec(idx + 1, chosen + j, s + j * v, ways * comb(m, j))

    rec(0, 0, Fraction(0), 1)
    return Fraction(good, comb(len(x), k))


def spike(n):
    """One large weight, n-1 equal small weights: (n-1, -1, ..., -1).

    A k-subset is nonnegative iff it contains the spike, so the
    proportion is C(n-1, k-1)/C(n, k) = k/n for every n and k.  This
    is the sharpness example: the minimum is at most k/n always.
    """
    return [Fraction(n - 1)] + [Fraction(-1)] * (n - 1)


def two_level_vector(n, p):
    """p copies of (n-p) and n-p copies of (-p); total sum zero."""
    return [Fraction(n - p)] * p + [Fraction(-p)] * (n - p)


def two_level_proportion(n, k, p):
    """Closed form for the two-level family.

    A k-subset with j of the p large weights has sum j*n - k*p, so it
    is nonnegative iff j >= ceil(k*p/n).
    """
    q = n - p
    j0 = -(-k * p // n)  # ceil
    count = sum(
        comb(p, j) * comb(q, k - j)
        for j in range(j0, k + 1)
        if j <= p and k - j <= q
    )
    return Fraction(count, comb(n, k))


def two_level_min(n, k):
    """Minimum proportion over the two-level family, with argmin p list."""
    values = [(two_level_proportion(n, k, p), p) for p in range(1, n)]
    best = min(v for v, _ in values)
    return best, [p for v, p in values if v == best]


def two_level_below(k, n_max):
    """All n <= n_max where some two-level list beats (goes below) k/n."""
    out = []
    for n in range(k + 1, n_max + 1):
        best, ps = two_level_min(n, k)
        if best < Fraction(k, n):
            out.append((n, best, ps))
    return out


def census_bounded(n, k, lo=-2, hi=2):
    """Census of nonincreasing integer lists in [lo, hi]^n with sum 0.

    Returns (count, min_proportion, argmin, violations) where
    violations counts lists whose proportion is below k/n.
    """
    count = 0
    best = None
    argmin = None
    violations = 0
    threshold = Fraction(k, n)
    cur = []

    def gen(pos, max_v, s):
        nonlocal count, best, argmin, violations
        if pos == n:
            if s == 0:
                count += 1
                p = proportion(cur, k)
                if best is None or p < best:
                    best, argmin = p, tuple(cur)
                if p < threshold:
                    violations += 1
            return
        rem = n - pos - 1
        for v in range(min(max_v, hi), lo - 1, -1):
            ns = s + v
            if ns + rem * lo <= 0 <= ns + rem * v:
                cur.append(v)
                gen(pos + 1, v, ns)
                cur.pop()

    gen(0, hi, 0)
    return count, best, argmin, violations


def three_level_grid(n, k, denom=20):
    """Best proportion over three-level lists on a rational grid.

    a copies of 1, b copies of t (grid step 1/denom), c = n-a-b copies
    of w = -(a + b*t)/c, with 1 > t > w so the levels are distinct
    and ordered.  Returns (best, (a, b, c, t, w)).
    """
    best = None
    argmin = None
    for a in range(1, n - 1):
        for b in range(1, n - a):
            c = n - a - b
            for ti in range(-2 * denom, denom):
                t = Fraction(ti, denom)
                w = -(a + b * t) / c
                if not (1 > t > w):
                    continue
                x = [Fraction(1)] * a + [t] * b + [w] * c
                p = proportion_grouped(x, k)
                if best is None or p < best:
                    best, argmin = p, (a, b, c, t, w)
    return best, argmin


def conditional_probs(x, k):
    """For each i, proportion of k-subsets containing i that are >= 0.

    The average over i equals the overall proportion (each good
    k-subset is counted k times), and the sequence is monotone in x_i
    by a swap argument.
    """
    n = len(x)
    out = []
    for i in range(n):
        rest = [x[j] for j in range(n) if j != i]
        good = sum(
            1
            for subset in combinations(range(n - 1), k - 1)
            if x[i] + sum(rest[j] for j in subset) >= 0
        )
        out.append(Fraction(good, comb(n - 1, k - 1)))
    return out


def complement_count(x, k):
    """#k-subsets with sum >= 0 equals #(n-k)-subsets with sum <= 0.

    Complementation negates the sum because the total is zero.
    Returns the pair of counts.
    """
    n = len(x)
    left = count_nonneg(x, k)
    right = sum(
        1
        for subset in combinations(range(n), n - k)
        if sum(x[i] for i in subset) <= 0
    )
    return left, right


def _solve_square(rows, rhs):
    """Exact Fraction Gaussian elimination; None if singular."""
    m = len(rows)
    a = [list(rows[i]) + [rhs[i]] for i in range(m)]
    for c in range(m):
        piv = next((r for r in range(c, m) if a[r][c] != 0), None)
        if piv is None:
            return None
        a[c], a[piv] = a[piv], a[c]
        d = a[c][c]
        a[c] = [v / d for v in a[c]]
        for r in range(m):
            if r != c and a[r][c] != 0:
                f = a[r][c]
                a[r] = [u - f * v for u, v in zip(a[r], a[c])]
    return [a[i][m] for i in range(m)]


def arrangement_vertices(n, k):
    """Vertices of the subset-sum hyperplane arrangement (exact).

    Inside {sum = 0}, cells where every k-subset sum has a fixed
    strict sign are cut out by the hyperplanes {subset sum = 0}.
    Slicing by x_0 = 1 or x_0 = -1, cell-closure vertices satisfy
    n-2 independent subset-sum equations; enumerate them all with
    exact Fraction solves and deduplicate.  Feasible only for
    small n.  Returns a set of tuples.
    """
    subsets = list(combinations(range(n), k))
    seen = set()
    for sign in (1, -1):
        for eqs in combinations(subsets, n - 2):
            rows = [[Fraction(1)] * n,
                    [Fraction(1)] + [Fraction(0)] * (n - 1)]
            rhs = [Fraction(0), Fraction(sign)]
            for subset in eqs:
                row = [Fraction(0)] * n
                for i in subset:
                    row[i] = Fraction(1)
                rows.append(row)
                rhs.append(Fraction(0))
            x = _solve_square(rows, rhs)
            if x is not None:
                seen.add(tuple(x))
    return seen


def vertex_perturbation_min(n, k, n_dirs=30, seed=7):
    """Search actual lists near arrangement vertices.

    Counting strictly positive subset sums *at* a vertex is
    misleading: many subset sums vanish there, and any generic
    perturbation turns about half of them positive.  So instead
    perturb each vertex by eps * d for seeded exact directions d
    (re-centred to stay zero-sum) and take the minimum proportion
    over these genuine lists -- an upper bound on the true minimum
    that probes the cells adjacent to vertices.
    Returns (best, argmin, n_vertices).
    """
    vertices = arrangement_vertices(n, k)
    rng = random.Random(seed)
    dirs = [[Fraction(rng.choice([-1, 0, 1])) for _ in range(n)]
            for _ in range(n_dirs)]
    eps = Fraction(1, 100)
    best = None
    argmin = None
    for x in vertices:
        for d in dirs:
            y = [x[i] + eps * d[i] for i in range(n)]
            mean = sum(y) / n
            y = [v - mean for v in y]
            p = proportion(y, k)
            if best is None or p < best:
                best, argmin = p, tuple(y)
    return best, argmin, len(vertices)


def random_levels_min(n, k, trials, seed):
    """Seeded exact search: few distinct integer levels, then centred.

    Levels are drawn from [-3, 3], assigned at random, and the exact
    mean is subtracted so the list is zero-sum over the rationals.
    Returns (best_proportion, argmin_sorted_desc).
    """
    rng = random.Random(seed)
    best = None
    argmin = None
    for _ in range(trials):
        m = rng.randint(2, 5)
        levels = [rng.randint(-3, 3) for _ in range(m)]
        x = [Fraction(rng.choice(levels)) for _ in range(n)]
        mean = sum(x) / n
        x = [v - mean for v in x]
        p = proportion_grouped(x, k)
        if best is None or p < best:
            best, argmin = p, tuple(sorted(x, reverse=True))
    return best, argmin


def perturbed_spike(n, eps):
    """Spike with eps moved from the spike to one small weight.

    x = (n-1-eps, -1+eps, -1, ..., -1).  For small eps > 0 the
    proportion stays k/n; the interesting thresholds are where a
    subset without the spike first becomes nonnegative.
    """
    x = [Fraction(n - 1) - eps, Fraction(-1) + eps]
    x += [Fraction(-1)] * (n - 2)
    return x
