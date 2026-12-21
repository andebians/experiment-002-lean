#!/usr/bin/env python3
"""Recompute the coefficient certificate of Proposition 4.3 by the recurrence of the manuscript.

Python standard library only; reads files, writes nothing; exit status 0 if every check passes.

The manuscript (Section 4, "The finite computation") describes how the 1946 integers c_m(pi) are
obtained.  This script follows that description literally and shares no code with
supplement/code/verify.py and supplement/code/prop43_certificate.py, which expand polynomials
in s and u instead.  Integers only.

1. Table 1: with A = 100u + 494s and B = 96s - 100u, every form L = m*s + b*u satisfies
   59000 L = P A + Q B for P = 100m + 96b and Q = 100m - 494b, and P, Q > 0.
2. Enumeration: the partitions of the nine forms into three triples are listed by choosing the two
   companions of the first form (28 ways) and then those of the first remaining form (10 ways);
   this gives 280 different partitions, and 278 without the rows and the columns.
3. Recurrence (4.3): the coefficients of a product of forms PA + QB are built up one factor at a
   time by g[m] <- P*g[m-1] + Q*g[m].  Formula (4.4) gives c_m(pi); all 1946 are positive.  For the
   columns the seven differences are 0 (the two boxes tie).
4. Every line of supplement/certificates/prop43_coefficients.txt agrees with this computation, and
   the file has exactly one line for each of the 278 partitions.
5. The worked example: the two quadratic products, their difference and the entries of Table 2, as
   computed from the factorisation (4.5), are the numbers printed in paper/note.tex, and the last
   column equals c_0(pi), ..., c_6(pi) from step 3.
"""
import itertools
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FORMS = {11: (1367, 59), 12: (277, 1), 13: (87, -1), 21: (107, -1), 22: (1877, 65), 23: (193, 1),
         31: (238, 1), 32: (61, -1), 33: (2273, 71)}
NAMES = sorted(FORMS)
PQ = dict((k, (100 * m + 96 * b, 100 * m - 494 * b)) for k, (m, b) in FORMS.items())
ROWS = ((11, 12, 13), (21, 22, 23), (31, 32, 33))
COLUMNS = ((11, 21, 31), (12, 22, 32), (13, 23, 33))
RESULTS = []


def check(label, ok, detail=""):
    RESULTS.append(bool(ok))
    print("%s  %s%s" % ("PASS" if ok else "FAIL", label, ("   [%s]" % detail) if detail else ""))


def times(g, pq):
    """One step of the recurrence (4.3): the coefficients of (P A + Q B) * sum g[m] A^m B^(r-m)."""
    p, q = pq
    r = len(g)
    return [(p * g[m - 1] if m > 0 else 0) + (q * g[m] if m < r else 0) for m in range(r + 1)]


def product(factors):
    g = [1]
    for pq in factors:
        g = times(g, pq)
    return g


def partitions():
    first = NAMES[0]
    for pair in itertools.combinations(NAMES[1:], 2):
        rest = [k for k in NAMES[1:] if k not in pair]
        for pair2 in itertools.combinations(rest[1:], 2):
            yield ((first,) + pair, (rest[0],) + pair2,
                   tuple(k for k in rest[1:] if k not in pair2))


def main():
    # [1] 59000 L = P A + Q B: compare the coefficients of s and of u
    check("[1] Table 1: 59000 L = P A + Q B with positive integers P, Q for the nine forms",
          all(494 * p + 96 * q == 59000 * m and 100 * p - 100 * q == 59000 * b and p > 0 and q > 0
              for (m, b), (p, q) in ((FORMS[k], PQ[k]) for k in NAMES)))

    # [2] enumeration
    parts = list(partitions())
    distinct = set(frozenset(p) for p in parts)
    check("[2] 28 * 10 = 280 partitions into three triples, all different",
          len(parts) == 280 and len(distinct) == 280
          and all(sorted(sum(p, ())) == NAMES for p in parts))
    others = [p for p in parts if frozenset(p) not in (frozenset(ROWS), frozenset(COLUMNS))]
    check("[2] 278 of them are neither the rows nor the columns", len(others) == 278)

    # [3] recurrence
    g = dict((t, product(PQ[k] for k in NAMES if k not in t))
             for t in itertools.combinations(NAMES, 3))

    def total(p):
        return [sum(g[t][m] for t in p) for m in range(7)]

    rows = total(ROWS)
    check("[3] the columns give the same seven numbers as the rows", total(COLUMNS) == rows)
    c = dict((p, [x - y for x, y in zip(total(p), rows)]) for p in others)
    values = [x for p in others for x in c[p]]
    check("[3] %d six-fold products; all %d integers c_m(pi) are positive" % (len(g), len(values)),
          len(g) == 84 and len(values) == 1946 and min(values) > 0,
          "smallest %d, largest %.3e" % (min(values), max(values)))

    # [4] the certificate file
    path = os.path.join(ROOT, "supplement", "certificates", "prop43_coefficients.txt")
    found, wrong = {}, 0
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if line.count("|") != 2 or ":" not in line or line.startswith("#"):
                continue
            left, right = line.split(":")
            p = tuple(tuple(int(k) for k in t.split(",")) for t in left.strip().split("|"))
            if frozenset(p) in found or p not in c or [int(x) for x in right.split()] != c[p]:
                wrong += 1
            found[frozenset(p)] = True
    check("[4] prop43_coefficients.txt: one line for each of the 278 partitions, and all "
          "coefficients agree", len(found) == 278 and wrong == 0,
          "%d lines, %d wrong" % (len(found), wrong))

    # [5] the worked example
    q1 = product((PQ[12], PQ[32]))
    q2 = product((PQ[13], PQ[23]))
    diff = [x - y for x, y in zip(q1, q2)]
    step = [diff, times(diff, (PQ[33][0] - PQ[22][0], PQ[33][1] - PQ[22][1]))]
    for k in (11, 21, 31):
        step.append(times(step[-1], PQ[k]))
    example = ((11, 21, 31), (12, 32, 33), (13, 22, 23))
    check("[5] worked example: the product (4.5) has the coefficients c_m(pi) of step 3",
          step[-1] == c[example], " ".join(str(x) for x in step[-1]))
    with open(os.path.join(ROOT, "paper", "note.tex"), encoding="utf-8") as fh:
        tex = "".join(fh.read().split())
    shown = ["&=%d\\,A^2+%d\\,AB+%d\\,B^2" % (q[2], q[1], q[0]) for q in (q1, q2)]
    shown.append("$%d\\,A^2+%d\\,AB+%d\\,B^2$" % (diff[2], diff[1], diff[0]))
    absent = [x for x in shown if x not in tex]
    table = re.search(r"\\label\{tab:worked\}.*?\\midrule(.*?)\\bottomrule", tex)
    cells = [row.split("&") for row in table.group(1).split("\\\\") if row] if table else []
    want = [["$%d$" % m] + ["$%d$" % s[m] if m < len(s) else "" for s in (step[1], step[2], step[4])]
            for m in range(7)]
    check("[5] worked example: the quadratic products, their difference and Table 2 are printed "
          "correctly in paper/note.tex", not absent and cells == want,
          "" if not absent and cells == want else "differences found")

    failed = RESULTS.count(False)
    print()
    print("%d checks, %d failed" % (len(RESULTS), failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
