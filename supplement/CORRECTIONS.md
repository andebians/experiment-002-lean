# Corrections to the archived supplement

The files in `code/`, `certificates/`, `data/` and `logs/` are kept unchanged, byte for byte as
published with version 1 (`SHA256SUMS.archive`). Two remarks in them are wrong. They are corrected
here and not in the files, so that the archive stays what it was. No theorem, proof, table, count or
Lean file depends on either remark.

## 1. No third box on the ray u/s = 53/55

**Where.** `code/recheck/RESULTS.md`, lines 33-34 ("integer points (55j,53j) carry a triple tie") and
line 231 ("a third box ties R and K"); the same words in the programs that write that file,
`code/recheck/make_results.py`, lines 44-47, and `code/recheck/claim3_attacks.py`, line 199.

**What is wrong.** On this ray a third *partition* of the nine values attains the minimum, namely
{L11,L21,L31 | L12,L32,L33 | L13,L22,L23}. It is not a third *box*. There L12·L32 = L13·L23, hence

    L12·L32·L33 = L13·L23·L33   and   L13·L22·L23 = L12·L22·L32,

so the partition has the same three side lengths as the column box. At (s,u) = (55,53) three
partitions attain the minimum and they form exactly two boxes, the row box and the column box. The
points of this ray are therefore not examples of a volume with three minimal boxes.

**Check.** `python3 code/verify.py`, the line of check [10] about `(s,u) = (55,53)`: "3 partitions,
2 boxes". The manuscript states it correctly (Section 8, second question).

## 2. The range of the Miller-Rabin test with the bases 2, 3, ..., 37

**Where.** The comments in `code/recheck/claim6_member.py`, line 32, and
`code/recheck/claim8_lifting.py`, line 215: "deterministic Miller-Rabin for n < 3.3e24" with the first
twelve primes as bases.

**What is wrong.** The bound is too large. The composite number

    318665857834031151167461 = 399165290221 · 798330580441   (about 3.19e23)

passes the test for all twelve bases 2, ..., 37 (it fails for the base 41). It is the least composite
number that does so, and 3317044064679887385961981 (about 3.3e24) is the corresponding number for the
first *thirteen* primes, 2, ..., 41: J. Sorenson and J. Webster, *Strong pseudoprimes to twelve prime
bases*, Math. Comp. 86 (2017), 985-1003, doi:10.1090/mcom/3134. (That the first number is composite and
passes the twelve bases was recomputed here; that it is the least one is quoted, not recomputed.)

**Why no result is affected.** The numbers tested are far below 3.19e23: the largest primes that these
two programs use are below 1e15. In addition both programs confirm by trial division every prime on
which a result rests. `checks/verify_3_search_counts.py` uses another set of bases, with a correct
bound, for numbers below 1e9.
