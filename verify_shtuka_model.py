"""Finite checks for the exploratory note, using only the Python 3.9+ standard library.

Checks two-row rank, Smith factors, the example on p. 12, rational carry
identities and the two states of the half-circle on p. 13. Does not test the
infinite-dimensional construction, descent assumptions or geometry.
All decisions use exact integers or fractions. Logs are for display only.
"""

from fractions import Fraction as F
from itertools import combinations, product
from math import floor, gcd, log

UNITS = ((1, 0), (0, 1))
PRIMES = (2, 3, 5, 7, 11)
LEVELS = tuple(F(i, 4) for i in range(5))


def det(x, y):
    return x[0] * y[1] - x[1] * y[0]


def rank_mod(columns, p):
    if any(det(x, y) % p for x, y in combinations(columns, 2)):
        return 2
    return int(any(a % p for column in columns for a in column))


def smith_factors(columns):
    """A two-row matrix of full rational rank, in column order."""
    first = gcd(*(abs(a) for column in columns for a in column))
    minor_gcd = gcd(*(abs(det(x, y)) for x, y in combinations(columns, 2)))
    assert first > 0 and minor_gcd > 0 and minor_gcd % (first * first) == 0
    return first, minor_gcd // first


def valuation(n, p):
    assert n > 0
    exponent = 0
    while n % p == 0:
        n //= p
        exponent += 1
    return exponent


def check_matrix(matrix, u, v):
    """Check one nonsingular two-column matrix and two quarter-grid weights."""
    determinant = abs(det(*matrix))
    columns = matrix + UNITS
    weights = (1, 1, u, v)
    layers = [tuple(c for c, w in zip(columns, weights) if w >= y)
              for y in LEVELS[1:]]
    factors = [smith_factors(layer) for layer in layers]
    divisors = [a * b for a, b in factors]
    assert all(determinant % d == 0 for d in divisors)
    losses = {}
    for p in PRIMES:
        best = max(weights[i] + weights[j]
                   for i, j in combinations(range(4), 2)
                   if det(columns[i], columns[j]) % p)
        ranks = [rank_mod(layer, p) for layer in layers]
        for rank, pair in zip(ranks, factors):
            assert 2 - rank == sum(s % p == 0 for s in pair)
        integral = F(sum(ranks), 4)
        bound = F(sum(valuation(d, p) for d in divisors), 4)
        assert best == integral
        assert 0 <= 2 - integral <= bound <= valuation(determinant, p)
        if determinant % p:
            assert integral == 2
        losses[p] = 2 - integral
    return losses, divisors


def matrix_grid():
    matrices = tests = 0
    for a, b, c, d in product(range(-2, 3), repeat=4):
        matrix = ((a, c), (b, d))
        if det(*matrix) == 0:
            continue
        assert abs(det(*matrix)) <= 8
        matrices += 1
        for u, v in product(LEVELS, repeat=2):
            losses, _ = check_matrix(matrix, u, v)
            tests += len(losses)
    assert (matrices, tests) == (496, 62000)
    print("matrices", matrices, "weight pairs", len(LEVELS)**2, "tests", tests)


def worked_example():
    losses, divisors = check_matrix(((6, 0), (6, 10)), F(1, 4), F(1, 2))
    assert divisors == [1, 6, 60, 60]
    assert losses == {2: F(5, 4), 3: F(3, 4), 5: F(1, 2), 7: 0, 11: 0}
    for p, loss in losses.items():
        assert loss == F(sum(valuation(d, p) for d in divisors), 4)
        print(p, "deficit", loss)
    print("weighted sum", sum(loss * log(p) for p, loss in losses.items()))


def step(phase, residue, elapsed, n):
    """Times are measured in units of log p."""
    carry = floor(phase + elapsed)
    return phase + elapsed - carry, (residue + carry) % n, carry


def time_grid():
    times = tuple(F(i, 6) for i in range(-12, 13))
    count = 0
    for n in (1, 2, 3, 4, 6):
        for z, i in product(range(n), range(6)):
            u = F(i, 6)
            for a, b in product(times, repeat=2):
                x, y, k = step(u, z, a, n)
                xx, yy, ell = step(x, y, b, n)
                assert (xx, yy, k + ell) == step(u, z, a + b, n)
                assert ((xx + yy) - (u + z + a + b)) % n == 0
                count += 1
    assert count == 60000
    print("suspension tests", count)


def half_circle():
    # With elapsed = 1 the carry is 1 for every phase in [0,1).
    # Each residue represents a complete half-circle of probability 1/2.
    initial = {0}
    shifted = {z for z in range(2) if step(F(0), z, 1, 2)[1] in initial}
    assert shifted == {1} and not initial.intersection(shifted)
    distance = F(len(initial ^ shifted), 2)
    assert distance == 1
    print("half-circle distance", distance)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Please run without -O or PYTHONOPTIMIZE to enable checks.")
    matrix_grid()
    worked_example()
    time_grid()
    half_circle()
