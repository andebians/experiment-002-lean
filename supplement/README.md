# Computational supplement

**Two remarks in the archived files are wrong; see [CORRECTIONS.md](CORRECTIONS.md):** at u/s = 53/55 there is no
"third box" (`code/recheck/RESULTS.md`, lines 33-34 and 231), and the stated range of a Miller-Rabin test is too large
(`code/recheck/claim6_member.py`, `code/recheck/claim8_lifting.py`). No result depends on them. The archived files are
not altered.

The files in `code/`, `certificates/`, `data/` and `logs/` are unchanged copies of the
directories of the same names in `experiments/002` of
[andebians/math-experiments](https://github.com/andebians/math-experiments) at commit
`0fa68d6e1923998b9ceea402be69581bb25a891e2b9e91d68c8d35d8f2126a14` (a SHA-256 object id; that
repository uses SHA-256 for git objects). `SHA256SUMS.archive` holds the archive's own checksums
of these 41 files; `shasum -a 256 -c SHA256SUMS.archive` (or `sha256sum -c`) in this directory
confirms that they are identical. The programs were written by the AI system that produced the
experiment (see the manuscript, statement on the use of AI); the data files were written during
the discovery session and name some programs by their paths at that time (`code/exhaustive3.c`
is now `code/search/exhaustive3.c`).

## Which file backs which statement of the manuscript

| statement | file | run in the certXiv replay |
|---|---|---|
| every finite computation of the proofs: the identities of Section 3, Table 1, the local conditions, the coefficients of Proposition 4.3 and of all unbalanced distributions, the Sturm certificates of Section 4, the member (282,−275) and the search s ≤ 320 that makes it the member of least volume, the examples of Smith and of the pull request, the lifting lemma on small cases, the constants of Sections 5 and 6 | `code/verify.py` (exact arithmetic, about one second); output of the archive's run: `logs/verify_output.txt` | yes, through `checks/verify_2_supplement.py` |
| the certificate of Proposition 4.3 (1946 positive integers) | `certificates/prop43_coefficients.txt`, checked by `code/prop43_certificate.py check`; output: `logs/prop43_certificate_check.txt` | yes, through `checks/verify_2_supplement.py` |
| 206 members of the family with s ≤ 40000 | `data/family_members_s_le_40000.txt`, written by `code/search/primepts.c`; each member confirmed by enumerating all its boxes: `data/family_members_verified.txt` (`code/search/verify_examples.py`) and `code/verify.py --members` | the list is recomputed by `checks/verify_3_search_counts.py`, and each member is rechecked by `code/verify.py` |
| 2219 members with s ≤ 200000 | `code/recheck/family_survey.py 200000` (output in `code/recheck/RESULTS.md`) | no (about 90 s); `checks/verify_3_search_counts.py 200000` recomputes it, transcript in `../logs/08_python_checks.txt` |
| the heuristic estimate (𝔖 ≈ 2727, about 221 expected members with s ≤ 40000) | `code/search/hl_predict.py` (the sector −4.9 ≤ u/s ≤ 0.95 of an earlier stage; it prints 2727.2 and 219.3) and `code/recheck/heuristic_density.py` (the cone of the manuscript) | recomputed for the cone of the manuscript by `checks/verify_3_search_counts.py` |
| exactly two volumes n ≤ 10¹¹ with more than one minimal 3-box, n₀ and n₁ | `data/exhaustive_search_1e11.txt`: output of `code/search/exhaustive3.c`, 400 ranges of 2.5·10⁸, and at the end a two-line summary of its validation against the naive program `code/search/naive3.c` on 220506 values of n (minimal half-surface and number of minimal boxes identical for every n; the output of that comparison value by value is not included) | no: C programs are not run by certXiv; that n₀ and n₁ have exactly two minimal boxes is rechecked by `code/verify.py` [8] |
| the volume 271460668059909618443346 and the volume of the pull request have exactly two minimal 3-boxes | `code/verify.py` [8] | yes |
| the lifting lemma (Lemma 6.1) for k = 2, 3, 4, all n up to 30000, 20000, 12000 and all primes T ∤ n with T ≤ 2⌊n^(1/k)⌋ + 12, about 9·10^5 pairs (n, T) with T^k > n, no exception | `code/recheck/claim8_lifting.py`, run as `python3 claim8_lifting.py 30000 20000 12000` (output in `code/recheck/RESULTS.md`); an earlier, smaller test (n up to 400, 300, 120, primes T < 60) is `code/search/lift_test.py` | only the small cases in `code/verify.py` [9] |
| independent recheck of all claims, written from scratch | `code/recheck/`, results and raw outputs in `code/recheck/RESULTS.md` (`python3 make_results.py`, about 80 s, rewrites that file) | no |
| the search that found the family | `code/search/` (`famsearch.c`, `relax4.c`, `tiegen.c`, `asearch.c`, `linefam.py`, `findlines.py`, `certify_line.py`, ...), raw outputs `data/zeta_family_search_raw.txt`, `data/obstruction_free_lines.txt`; the search over volumes with few prime factors: `code/search/smooth3.c`, `data/few_prime_search_summary.txt` | no; not used in any proof |

## Commands

From this directory (`supplement/`):

    python3 code/verify.py --members data/family_members_s_le_40000.txt
    python3 code/prop43_certificate.py check
    cc -O2 -o /tmp/primepts code/search/primepts.c -lm
    /tmp/primepts 40000 -4.94 0.96 1367 277 87 107 1877 193 238 61 2273 59 1 -1 -1 65 1 1 -1 71
    cc -O2 -o /tmp/exhaustive3 code/search/exhaustive3.c -lm
    /tmp/exhaustive3 3000000002 3250000001          # the range that contains n0 = 3232819590
    (cd code/recheck && python3 make_results.py)    # rewrites code/recheck/RESULTS.md

In its check [11], `code/verify.py` skips here, in one INFO line, the comparison of the Lean
statement and the checksums printed in the note with the Lean files, because it looks for the note
and the Lean package in the layout of the archive; `../checks/verify_2_supplement.py` makes the
same comparison for this repository.

`logs/verify_output.txt` is the output of the archive's run with version 1. The checksum prefixes of Lean files in its
last lines (`ee9394d3ccaf`, `c2cf47b135f8`) are those of the earlier layout of the Lean package, not of the files in this
repository; the table "Versions" in `../README.md` relates manuscripts, commits and replays.
