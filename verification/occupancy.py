"""Finite exact checks for the replacement and sign bounds in hidden-lower.md."""

from fractions import Fraction
from math import comb


def _occupancy(n: int, b: int) -> None:
    k = 256 * ((n + b - 1) // b)
    # Among 2k equally likely outcomes, one gives the chosen positive label,
    # k give zero, and k-1 give other positive labels.
    total = (2 * k) ** n
    reciprocal_bound = Fraction(2 * (2**n - 1), n * 2**n)
    cost = Fraction(0)
    squares = pairs = 0
    for s in range(b + 1, n + 1):
        # Sum the joint counts over all possible numbers of original zeros.
        weights = [
            comb(n, s) * comb(n - s, z) * k**z * (k - 1) ** (n - s - z)
            for z in range(n - s + 1)
        ]
        count = sum(weights)
        if count != comb(n, s) * (2 * k - 1) ** (n - s):
            raise AssertionError(("marginal count", n, b, s))
        weighted = sum(Fraction(w, s + z) for z, w in enumerate(weights))
        if weighted > count * reciprocal_bound:
            raise AssertionError(("conditional reciprocal", n, b, s))
        cost += 2 * k * s**2 * weighted / total
        squares += s**2 * count
        pairs += s * (s - 1) * count

    # Independently count assignments after fixing two ordered successes.
    tail = sum(
        comb(n - 2, j) * (2 * k - 1) ** (n - 2 - j)
        for j in range(b - 1, n - 1)
    )
    if pairs != n * (n - 1) * tail:
        raise AssertionError(("ordered pairs", n, b))
    square_bound = Fraction(4 * k * squares, n * total)
    pair_bound = Fraction(8 * k * pairs, n * total)
    if not cost <= square_bound <= pair_bound <= Fraction(1, 128):
        raise AssertionError(("replacement cost", n, b, cost, square_bound, pair_bound))


def _signs(k: int) -> None:
    # W = 2j-k. Squaring the strict cutoff avoids rounding at perfect squares.
    bad = sum(
        comb(k, j) for j in range(k + 1) if (32 * (2 * j - k)) ** 2 < k
    )
    if 32 * bad > 3 * 2**k:
        raise AssertionError(("small sign sum", k))
    if (k + 1) * comb(k, k // 2) ** 2 > 2 ** (2 * k):
        raise AssertionError(("central point mass", k))


def check() -> None:
    """Run the finite checks and raise AssertionError on any discrepancy."""
    cases = 0
    for n in range(2, 28):
        for b in range(1, n):
            _occupancy(n, b)
            cases += 1
    for k in range(256, 24 * 256 + 1, 256):
        _signs(k)
    for d in range(2, 16):
        v = Fraction(2 * (d // 2), d)
        if (v / 128) ** 2 < Fraction(d, 768**2):
            raise AssertionError(("sign distance", d))
    print(
        f"Exact checks passed for {cases} occupancy cases, "
        "24 sign sums and the distance bound for d = 2 through 15."
    )


if __name__ == "__main__":
    check()
