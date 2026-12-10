#!/usr/bin/env python3
"""Recompute the search count and the numerical estimate reported in the manuscript.

Python standard library only; reads files, writes nothing; exit status 0 if every check passes.
This program is new in version 2 of this repository.  It does not use the programs of
supplement/code; it recomputes their results independently.

1. Members of the family with s <= 40000 (Section 8 of the manuscript: "206 points"):
   all integer points (s, u) with 1 <= s <= 40000 and -494 s <= 100 u <= 96 s at which the nine
   forms L_ij(s, u) are prime.  Exact method: for each s, a sieve over the u-interval of the cone.
   Residue classes modulo 2, 3, 5, 7 are removed with a periodic pattern of length 210, and for
   each prime 11 <= p <= 31 and each form the class of u on which p divides the form is struck
   out.  This is legitimate because on the cone every value is at least 60.04 s >= 120 > p for
   s >= 2 (s = 1 is tested directly).  The survivors are tested with a Miller-Rabin test with the
   bases 2, 3, 5, 7, 11, 13, 17, which is deterministic below 3.4 * 10^14 (all values here are
   below 10^9).  The result must equal, point for point, the list
   supplement/data/family_members_s_le_40000.txt written by the search of the experiment.
   With the argument 200000 the search runs up to s <= 200000 and must find 2219 points (the
   count stated in Section 8), the first 206 of them being those of the list; this takes about a
   minute and a half on a laptop and is not part of the replay on certXiv (see certxiv.json).
2. The first four members by s are (282,-275), (408,-1913), (1896,-8345), (2364,-2959), and
   (282,-275) is the only member with s <= 320 (as stated in Section 8; together with the size
   bound for s >= 321, checked in supplement/code/verify.py [7], this makes it the member of
   least volume).
3. The remark "Numerical check" of Section 5 (a heuristic, floating point): beta_2 = 128 exactly;
   the product of the local
   factors beta_p over p <= 20000 is 2727 after rounding; the predicted number of members with
   s <= 40000, S * integral over the cone with 1 <= s <= 40000 of ds du / prod log L_ij(s, u),
   is 221 after rounding.
"""
import math
import os
import sys
import time
from fractions import Fraction

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MEMBERS_FILE = os.path.join(ROOT, "supplement", "data", "family_members_s_le_40000.txt")

# L_ij(s, u) = M * s + B * u, in the order L11, L12, L13, L21, L22, L23, L31, L32, L33
FORMS = [(1367, 59), (277, 1), (87, -1), (107, -1), (1877, 65), (193, 1), (238, 1), (61, -1),
         (2273, 71)]
EXPECTED = {40000: 206, 200000: 2219}

RESULTS = []


def check(label, ok, detail=""):
    RESULTS.append(bool(ok))
    print("%s  %s%s" % ("PASS" if ok else "FAIL", label, ("   [%s]" % detail) if detail else ""))
    sys.stdout.flush()


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17):
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def in_cone(s, u):
    return s >= 1 and -494 * s <= 100 * u <= 96 * s


def all_prime(s, u):
    return all(is_prime(m * s + b * u) for m, b in FORMS)


def members_up_to(smax):
    wheel = 210
    sieve_primes = [11, 13, 17, 19, 23, 29, 31]
    inverse = {p: [pow(b, -1, p) if b % p else None for _, b in FORMS] for p in sieve_primes}
    pattern_cache = {}
    zeros = memoryview(bytes(10 * smax // 2 + 10))
    out = []
    for s in range(1, smax + 1):
        umin = -((494 * s) // 100)          # least integer u with -494 s <= 100 u
        umax = (96 * s) // 100              # largest integer u with 100 u <= 96 s
        if s == 1:
            out.extend((s, u) for u in range(umin, umax + 1) if all_prime(s, u))
            continue
        key = s % wheel
        pat = pattern_cache.get(key)
        if pat is None:                     # admissible u modulo 210 for this s modulo 210
            pat = bytes(1 if all((m * s + b * u) % q for m, b in FORMS for q in (2, 3, 5, 7)) else 0
                        for u in range(wheel))
            pattern_cache[key] = pat
        if 1 not in pat:
            continue
        n = umax - umin + 1
        off = umin % wheel                  # alive[j] corresponds to u = umin + j
        alive = bytearray((pat[off:] + pat * (n // wheel + 2))[:n])
        for p in sieve_primes:
            inv = inverse[p]
            for k, (m, b) in enumerate(FORMS):
                if inv[k] is None:          # p divides b: p divides the form for all u or for none
                    if (m * s) % p == 0:
                        alive = bytearray(n)
                    continue
                r = (-m * s * inv[k]) % p   # p divides m s + b u  <=>  u = r (mod p)
                j0 = (r - umin) % p
                if j0 < n:
                    cnt = (n - 1 - j0) // p + 1
                    alive[j0::p] = zeros[:cnt]
        j = alive.find(1)
        while j >= 0:
            u = umin + j
            if all_prime(s, u):
                out.append((s, u))
            j = alive.find(1, j + 1)
    return out


def local_factor(p):
    lines = set()
    for m, b in FORMS:
        lines.add("inf" if b % p == 0 else (-m * pow(b, -1, p)) % p)
    nu = len(lines)                          # points of P^1(Z/p) at which some form vanishes
    return Fraction(p * p - 1 - (p - 1) * nu, p * p) / Fraction(p - 1, p) ** 9


def primes_up_to(n):
    sv = bytearray([1]) * (n + 1)
    sv[0] = sv[1] = 0
    for i in range(2, math.isqrt(n) + 1):
        if sv[i]:
            sv[i * i::i] = bytes(len(range(i * i, n + 1, i)))
    return [i for i in range(n + 1) if sv[i]]


def prediction(S, X, nx=4000, nt=400):
    """S * int_{1 <= s <= X} int_{-4.94 s <= u <= 0.96 s} du ds / prod log L(s, u), midpoint rule
    in x = log s and t = u / s (du ds = s^2 dt dx)."""
    lo, hi = -4.94, 0.96
    hx, ht = math.log(X) / nx, (hi - lo) / nt
    logl = []
    for j in range(nt):
        t = lo + (j + 0.5) * ht
        logl.append([math.log(m + b * t) for m, b in FORMS])
    total = 0.0
    for i in range(nx):
        x = (i + 0.5) * hx
        inner = 0.0
        for row in logl:
            pr = 1.0
            for lv in row:
                pr *= x + lv
            inner += 1.0 / pr
        total += math.exp(2 * x) * inner
    return S * total * hx * ht


def main(argv):
    smax = int(argv[1]) if len(argv) > 1 else 40000
    if smax not in EXPECTED:
        raise SystemExit("usage: verify_3_search_counts.py [40000 | 200000]")
    t0 = time.time()
    found = members_up_to(smax)
    listed = []
    with open(MEMBERS_FILE, encoding="utf-8") as fh:
        for line in fh:
            tok = line.split()
            if len(tok) >= 2 and tok[0].startswith("s=") and tok[1].startswith("u="):
                listed.append((int(tok[0][2:]), int(tok[1][2:])))
    upto = [p for p in found if p[0] <= 40000]
    check("[1] the integer points of the cone with s <= 40000 at which all nine forms are prime are "
          "exactly the points listed in supplement/data/family_members_s_le_40000.txt",
          upto == listed and len(upto) == 206 and all(in_cone(s, u) for s, u in found),
          "found %d, listed %d" % (len(upto), len(listed)))
    check("[1] number of such points with s <= %d: %d" % (smax, EXPECTED[smax]),
          len(found) == EXPECTED[smax], "found %d in %.1f s" % (len(found), time.time() - t0))
    check("[2] the first four members are (282,-275), (408,-1913), (1896,-8345), (2364,-2959), "
          "and (282,-275) is the only one with s <= 320",
          found[:4] == [(282, -275), (408, -1913), (1896, -8345), (2364, -2959)]
          and [p for p in found if p[0] <= 320] == [(282, -275)])

    t0 = time.time()
    beta2 = local_factor(2)
    S = 1.0
    for p in primes_up_to(20000):
        S *= float(local_factor(p))
    check("[3] heuristic of Section 5: beta_2 = 128 and the product of beta_p over p <= 20000 is "
          "2727 (rounded)", beta2 == 128 and round(S) == 2727, "S = %.2f" % S)
    pred = prediction(S, 40000)
    check("[3] heuristic of Section 5: predicted number of members with s <= 40000 is 221 "
          "(rounded); observed 206", round(pred) == 221,
          "prediction %.2f, %.1f s" % (pred, time.time() - t0))

    failed = RESULTS.count(False)
    print()
    print("%d checks, %d failed" % (len(RESULTS), failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
