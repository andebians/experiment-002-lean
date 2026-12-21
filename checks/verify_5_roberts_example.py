#!/usr/bin/env python3
"""Recompute the examples of J. Roberts and T. B. Hughes that Section 8 of the manuscript cites.

Python standard library only; reads and writes nothing; exit status 0 if every check passes.

Roberts (Zenodo, doi:10.5281/zenodo.25026287, 9 December 2026) gives the volume

    n = 3 * 19 * 71 * 109 * 131 * 457 * 661 * 3541^2 = 218877193308559788381

with the two minimal 3-boxes {4776809, 6525503, 7021803} and {4854711, 6147961, 7333411}.
This script checks what the manuscript states about it, by its own enumeration:

1. the eight bases are prime, their product with these exponents is n, and n has 384 divisors;
2. n is not squarefree, and no cube t^3 with t > 1 divides n (every exponent is at most 2), so n
   is not of the form t^3 m with t > 1 and is primitive in the sense of Section 1;
3. among all 3-boxes {a <= b <= c} of volume n (every divisor a with a^3 <= n, every divisor b
   of n/a with a <= b and b^2 <= n/a), the least half-surface ab + bc + ca is attained by exactly
   the two boxes above.

Hughes (Zenodo, doi:10.5281/zenodo.25087638, 11 December 2026) gives the volume

    v = 136541609120 = 2^5 * 5 * 7 * 17 * 19 * 37 * 101^2

with the two minimal 3-boxes {3838, 5656, 6290} and {4040, 4921, 6868}.  Checked in the same way:

4. these two are the only minimal 3-boxes of volume v;
5. t^3 divides v with t > 1 only for t = 2, and v/8 has exactly one minimal 3-box, so v is
   primitive in the sense of Section 1.
"""
import sys

FACTORS = [(3, 1), (19, 1), (71, 1), (109, 1), (131, 1), (457, 1), (661, 1), (3541, 2)]
VOLUME = 218877193308559788381
BOXES = [(4776809, 6525503, 7021803), (4854711, 6147961, 7333411)]

RESULTS = []


def check(label, ok, detail=""):
    RESULTS.append(bool(ok))
    print("%s  %s%s" % ("PASS" if ok else "FAIL", label, ("   [%s]" % detail) if detail else ""))


def is_prime(p):
    if p < 2:
        return False
    d = 2
    while d * d <= p:
        if p % d == 0:
            return False
        d += 1
    return True


def boxes_by_surface(factors):
    """Volume and dictionary half-surface -> list of 3-boxes a <= b <= c, by enumeration."""
    n, divs = 1, [1]
    for p, e in factors:
        n *= p ** e
        divs = [d * p ** i for d in divs for i in range(e + 1)]
    divs.sort()
    values = {}
    for a in divs:
        if a ** 3 > n:
            break
        m = n // a
        for b in divs:
            if b < a or m % b:
                continue
            if b * b > m:
                break
            c = m // b
            values.setdefault(a * b + b * c + c * a, []).append((a, b, c))
    return n, values


def hughes():
    factors = [(2, 5), (5, 1), (7, 1), (17, 1), (19, 1), (37, 1), (101, 2)]
    v, values = boxes_by_surface(factors)
    least = min(values)
    check("[4] the minimal 3-boxes of volume 136541609120 are exactly {3838, 5656, 6290} and "
          "{4040, 4921, 6868}",
          v == 136541609120 and all(is_prime(p) for p, _ in factors)
          and sorted(values[least]) == [(3838, 5656, 6290), (4040, 4921, 6868)],
          "%d boxes enumerated; least half-surface %d" % (sum(map(len, values.values())), least))
    cubes = [t for t in range(2, int(round(v ** (1 / 3))) + 2) if v % t ** 3 == 0]
    w, smaller = boxes_by_surface([(2, 2)] + factors[1:])
    check("[5] t^3 divides this volume with t > 1 only for t = 2, and v/8 has one minimal 3-box",
          cubes == [2] and 8 * w == v and len(smaller[min(smaller)]) == 1,
          "v/8 = %d, minimal box %s" % (w, smaller[min(smaller)]))


def main():
    n = 1
    for p, e in FACTORS:
        n *= p ** e
    divisors = [1]
    for p, e in FACTORS:
        divisors = [d * p ** i for d in divisors for i in range(e + 1)]
    divisors.sort()
    check("[1] 3 * 19 * 71 * 109 * 131 * 457 * 661 * 3541^2 = %d, the bases are prime, and it has "
          "384 divisors" % VOLUME,
          n == VOLUME and all(is_prime(p) for p, _ in FACTORS) and len(divisors) == 384
          and all(n % d == 0 for d in divisors) and len(set(divisors)) == 384,
          "%d divisors" % len(divisors))

    check("[2] n is not squarefree, and t^3 divides n only for t = 1 (largest exponent 2)",
          any(e >= 2 for _, e in FACTORS) and max(e for _, e in FACTORS) == 2)

    values = {}
    for a in divisors:
        if a ** 3 > n:
            break
        m = n // a
        for b in divisors:
            if b < a or m % b:
                continue
            if b * b > m:
                break
            c = m // b
            values.setdefault(a * b + b * c + c * a, []).append((a, b, c))
    least = min(values)
    second = min(v for v in values if v != least)
    minimal = sorted(values[least])
    check("[3] the least half-surface of a 3-box of volume n is attained exactly by "
          "{4776809, 6525503, 7021803} and {4854711, 6147961, 7333411}",
          minimal == sorted(BOXES) and all(a * b * c == n for a, b, c in BOXES),
          "%d boxes enumerated; least half-surface %d, attained by %s; next value %d"
          % (sum(len(v) for v in values.values()), least, minimal, second))

    hughes()

    failed = RESULTS.count(False)
    print()
    print("%d checks, %d failed" % (len(RESULTS), failed))
    return 1 if failed or not RESULTS else 0


if __name__ == "__main__":
    sys.exit(main())
