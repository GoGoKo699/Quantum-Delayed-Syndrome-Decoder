"""Exact finite checks for the odd-block memory law. Python standard library."""

from fractions import Fraction as F
from itertools import combinations
from math import prod


def masks(n, size):
    return [sum(1 << i for i in group) for group in combinations(range(n), size)]


def graph_check(n):
    """Compute the truth tables and eligible first-order links by enumeration."""
    m = n // 2
    words = range(1 << n)
    shell = masks(n, m)
    signatures = {
        tuple((x ^ y).bit_count() <= m for x in shell)
        for y in words
    }
    assert len(signatures) == 2**n

    # A bit in the mask denotes a minus sign. Allow either representative.
    tests = [x for x in words if abs(n - 2 * x.bit_count()) in (1, 3)]
    edges = 0
    for y in words:
        for i in range(n):
            bit = 1 << i
            z = y ^ bit
            if z < y:
                continue
            sums = {
                n - 2 * x.bit_count()
                for x in tests if not x & bit
                and ((x ^ y) & ~bit).bit_count() == m
            }
            if y == 0 or z == (1 << n) - 1:
                assert len(sums) == 1
            else:
                assert len(sums) >= 2
                edges += 1
    assert edges == n * (2**(n - 1) - 2)
    return len(signatures), edges


def weighted_entry(n, x, y, z, p, eta):
    """Lowest Taylor term of the weighted difference between words x and -x.

    In the X eigenbasis the incoming flag has diagonal entries
    (1 +/- sign * (1-2*eta) * sqrt(1-c*c))/2 and off-diagonal c/2.
    Use the coefficient at order Hamming(y,z), before any sign projection.
    """
    def word(mask):
        prior = p**mask.bit_count() * (1 - p)**(n - mask.bit_count())
        return prior * prod(
            F(1, 2) if (y ^ z) & (1 << i)
            else eta if (mask ^ y) & (1 << i)
            else 1 - eta
            for i in range(n)
        )

    return word(x) - word(x ^ ((1 << n) - 1))


def projection(n, x, vertices, p, eta):
    """Leading entries of P by P^2=P and DP=PD on a two-flip square."""
    y, i, j, z = vertices
    d = {
        (a, b): weighted_entry(n, x, a, b, p, eta)
        for a in vertices for b in vertices
    }
    assert all(d[a, a] for a in vertices)
    q = {a: int(d[a, a] > 0) for a in vertices}
    assert q[y] != q[z]

    def first(a, b):
        if q[a] == q[b]:
            return F(0)
        return (q[a] - q[b]) * d[a, b] / (d[a, a] - d[b, b])

    second = (q[y] - q[z]) * d[y, z]
    for mid in (i, j):
        second += first(y, mid) * d[mid, z] - d[y, mid] * first(mid, z)
    second /= d[y, y] - d[z, z]
    return q, first, second


def commutator(n, y, p, eta):
    """Coefficient of c^2 at y and the word with its first two signs toggled."""
    vertices = (y, y ^ 1, y ^ 2, y ^ 3)
    _, i, j, z = vertices
    x, w = ((2**k - 1) << 2 for k in (n // 2, n // 2 - 1))
    a, da, ta = projection(n, x, vertices, p, eta)
    b, db, tb = projection(n, w, vertices, p, eta)
    for u, v in ((y, i), (y, j), (i, z), (j, z)):
        assert (a[u] - a[v]) * db(u, v) == (b[u] - b[v]) * da(u, v)
    value = (a[y] - a[z]) * tb - (b[y] - b[z]) * ta
    for mid in (i, j):
        value += da(y, mid) * db(mid, z) - db(y, mid) * da(mid, z)
    return value


def factored(p, eta, minus):
    u = (1 - 2 * p) * (-1 if minus else 1)
    v = (3 * u + u**3) / (1 + 3 * u**2)
    t = 1 - 2 * eta
    assert abs(u) < abs(v) < t
    return ((t * (1 + u * v) + u - v)
            * ((1 + t**2) * (u - v) - 2 * t * (1 - u * v))
            / (4 * t**2 * (t * u - 1) * (t * v + 1)))


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    for n in (3, 5, 7, 9):
        words, edges = graph_check(n)
        for p, eta in [(F(2, 5), F(1, 8)), (F(1, 4), F(1, 50)),
                       (F(3, 7), F(1, 4))]:
            for endpoint in (0, 2**n - 1):
                raw = commutator(n, endpoint, p, eta)
                assert raw == factored(p, eta, bool(endpoint)) > 0
        print(f"n={n}: {words} signatures, {edges} interior links, both endpoints linked")
    print("Odd-block memory checks passed.")


if __name__ == "__main__":
    main()
