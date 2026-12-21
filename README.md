# Infinitely many squarefree volumes with nonunique minimum-surface integral boxes

Lean package, programs, data, transcripts and source of the manuscript of the same title
(certXiv:2612.00057), **manuscript version 4**, 21 December 2026.

An integral 3-box of volume n is a multiset {a, b, c} of positive integers with abc = n; it is minimal
if ab + ac + bc is least possible. The manuscript shows that infinitely many squarefree n have exactly
two minimal 3-boxes. The mathematics and the text were produced by AI systems; no human expert has
reviewed them.

## Claims and evidence

| claim | evidence | where |
|---|---|---|
| **Theorem 2.1.** If nine explicit linear forms in (s, u) are prime at an integer point of an explicit cone, their product is squarefree and has exactly two minimal 3-boxes | written proof; **Lean 4 kernel** (complete statement) | manuscript §§3, 4; `BoxFamily.Paper.theorem_2_1` in `BoxFamily.lean` |
| Example 2.4: the volume at (282, −275) is squarefree and has exactly two minimal 3-boxes | **Lean 4 kernel**; computation | `BoxFamily.Paper.example_282_squarefree`, `BoxFamily.Paper.example_282_exactly_two` |
| `minimum_surface_box_unique` of Formal Conjectures is false (known before this work) | **Lean 4 kernel** | `BoxFamily.Paper.minimum_surface_box_unique_false` |
| **Theorem 2.2, Corollary 2.3.** Infinitely many such points and volumes; lower bound X^(2/9) (log X)^(−9) | written proof from Theorem 2.1 and published theorems on primes; **not formalised** | manuscript §5 |
| Lemma 6.1, Corollary 6.2 (higher dimensions; no novelty claimed for the lemma) | written proof; **not formalised** | manuscript §6 |
| Explicit boxes and least volume in Example 2.4; numbers in Remarks 4.4 and 5.2 and in Section 8 | **finite computation** outside the kernel | table "Computations" below |

The Lean package does not prove that the hypotheses of Theorem 2.1 hold infinitely often.

## Check it

With [elan](https://github.com/leanprover/elan) and Python 3 (standard library only):

    lake exe cache get                                # Mathlib build cache
    lake build                                        # expected: "Build completed successfully"
    lake env lean BoxFamily/Audit.lean                # expected axioms: propext, Classical.choice, Quot.sound
    lake env leanchecker BoxFamily BoxFamily.Spec BoxFamily.Core BoxFamily.Main BoxFamily.Audit   # exit status 0
    for f in checks/verify_*.py; do python3 $f; done  # each ends with "N checks, 0 failed"; about 15 s in all

Lean 4.33.1 (`lean-toolchain`) and Mathlib v4.33.1 = `0df444a360eaa60ab8c11dca51a86af692955474`
(`lake-manifest.json`) are pinned. Recorded outputs of all these commands are in `logs/`.

**To inspect the formal statement** it suffices to read `BoxFamily/Spec.lean` (the definitions, copied from
Formal Conjectures), `BoxFamily.lean` (the statements) and four short definitions: `BoxFamily.Perm3`,
`BoxFamily.vals`, `BoxFamily.vol` in `BoxFamily/Main.lean` and `BoxFamily.forms` in `BoxFamily/Core.lean`.
The statements as elaborated by Lean are in `logs/03_axioms.txt`. The central kernel computation is the theorem
`chk_all` in `BoxFamily/Core.lean` (all 3⁹ distributions of the nine values, `decide +kernel`).

## Computations

Three statements about the members of the family (points of the cone at which the nine forms are prime) are
different in kind and are established by different runs:

| | statement | command | recorded output |
|---|---|---|---|
| (a) | each of the **206 listed** members with s ≤ 40000 has exactly two minimal boxes (all 3281 boxes of each enumerated). This says nothing about completeness of the list | `python3 supplement/code/verify.py --members supplement/data/family_members_s_le_40000.txt` (run by `checks/verify_2_supplement.py`) | `logs/08_python_checks.txt`, line 51 |
| (b) | the list is **complete** for s ≤ 40000: exhaustive search of the cone by an independent program | `python3 checks/verify_3_search_counts.py` (4 s) | `logs/08_python_checks.txt`, lines 85-94 |
| (c) | supplementary: exhaustive search for **s ≤ 200000**, 2219 members | `python3 checks/verify_3_search_counts.py 200000` (about 90 s; not run by certXiv) | `logs/08_python_checks.txt`, lines 97-106 |
| (d) | supplementary: each of the 2219 members has exactly two minimal boxes | `cd supplement/code/recheck && python3 family_survey.py 200000` (about 100 s; not run by certXiv) | `supplement/code/recheck/RESULTS.md`, line 426 (8 December 2026) |

The certificate of Proposition 4.3 (278 partitions, 1946 positive integers,
`supplement/certificates/prop43_coefficients.txt`) is checked in three ways:

| method | command | recorded output in `logs/08_python_checks.txt` |
|---|---|---|
| enumeration and recurrence as written in Section 4 of the manuscript, with its worked example | `python3 checks/verify_6_recurrence.py` | lines 119-131 |
| expansion as polynomials in s and u | `python3 supplement/code/prop43_certificate.py check` | lines 71-75 |
| Sturm sequences on the interval −4.94 ≤ u/s ≤ 0.96, without the certificate | `python3 supplement/code/verify.py`, check [10] | lines beginning `PASS  [10]` |

The six scripts in `checks/` are the ones certXiv runs (`certxiv.json`):

| script | what it checks |
|---|---|
| `verify_1_spec_copy.py` | `BoxFamily/Spec.lean` copies the definitions of the Formal Conjectures file byte for byte |
| `verify_2_supplement.py` | runs the archived verifier (47 checks) and certificate check; compares the Lean statement and the checksums printed in `paper/note.tex` with the Lean files; compares the files of `supplement/` with the archive's checksums |
| `verify_3_search_counts.py` | the searches (b) and (c), and the heuristic estimate of Remark 5.2 |
| `verify_4_sources_and_logs.py` | no `sorry`, `axiom`, `native_decide` or similar in the Lean files; the transcripts in `logs/` belong to exactly the present files (SHA-256) and record success |
| `verify_5_roberts_example.py` | the examples of J. Roberts and T. B. Hughes cited in Section 8 |
| `verify_6_recurrence.py` | the certificate by the recurrence, and the worked example printed in the manuscript |

The search over all volumes n ≤ 10¹¹ (Section 8) was made once, on 8 December 2026, by the C program
`supplement/code/search/exhaustive3.c`; its output is `supplement/data/exhaustive_search_1e11.txt`. It is reported in
the manuscript as an observation, not as a theorem.

**Known errors in the archived supplement.** Two remarks in it are wrong, on a "third box" at u/s = 53/55 and on the
range of a primality test. See [`supplement/CORRECTIONS.md`](supplement/CORRECTIONS.md). No result depends on them.

## Versions

| manuscript | repository commit | Lean package | certXiv replays of that commit |
|---|---|---|---|
| v1 (9 Dec 2026) | `645033028cc36d90c00977ebbf3cac337c9fec2c` | as in the archive; imports Formal Conjectures | two text scans (9 and 10 Dec); a Lean replay of 9 Dec was cancelled without a result (the record names no commit for it) |
| v2 (10 Dec 2026) | `8ae8031ac35f59c8314493046861984b71d03375` | self-contained, definitions copied | Lean, TCB-0: 10 Dec (`job-77aa8cf1b104`), 11 Dec (`job-50781db62423`), 21 Dec (`job-67739a215ed6`); Python, TCB-2: 10, 11, 17 and 21 Dec |
| v3 (17 Dec 2026; the text is dated 18 Dec) | the same commit `8ae8031a…`; `paper/` there holds the text of v2 | the same | the same |
| v4 (21 Dec 2026) | this version; the certXiv record names the commit | Lean files unchanged from v2 | see the certXiv record |

The review of v3 (19 December 2026) refers to the Python replay `job-920d4573881e` of 17 December; the Lean replays of the
same commit are the ones listed above. A certXiv Lean replay covers the five modules of the package, that is the statements marked
"Lean 4 kernel" above for the definitions copied into `BoxFamily/Spec.lean`. It does not compile `fidelity/`.

The numbers 1 to 4 count manuscripts. Checksums of Lean files that begin differently, such as those of
`BoxFamily/Core.lean` and `BoxFamily/Main.lean` in `supplement/logs/verify_output.txt` (`ee9394d3…`, `c2cf47b1…`), belong to the
earlier layout of the package (v1), which is in the archive of the experiment. The current ones are printed in the
manuscript, Section 7, and in `logs/01_environment.txt`.

## The definitions are those of Formal Conjectures

`SideTuple`, `halfSurfaceArea`, `IsAdmissible` and `IsMinimizer` come from
`FormalConjectures/Arxiv/2602.02349/IntegralBoxUniqueness.lean` in
[google-deepmind/formal-conjectures](https://github.com/google-deepmind/formal-conjectures) at commit
`599cfdfc8758de33186b134b3da34563305b7e9c`. Importing that file compiles 281 further modules from source, which most
likely does not fit certXiv's time limit for the build. Therefore

- `upstream/IntegralBoxUniqueness.lean.txt` is a byte-identical copy of the file (Apache 2.0, `upstream/LICENSE`). It states
  the open problem with a placeholder proof (`sorry`), as usual there; it is reference data and is not compiled;
- `BoxFamily/Spec.lean` copies the definitions and the body of the statement; `checks/verify_1_spec_copy.py` compares them;
- the separate Lake project `fidelity/` imports the original file, proves by `rfl` that the copies equal the originals, and
  restates the main results with the original definitions. It is not part of the certXiv replay. Its build and kernel replay are
  recorded in `logs/06_fidelity_build.txt` and `logs/07_fidelity_leanchecker.txt`. To repeat:
  `(cd fidelity && lake exe cache get && lake build)`, several minutes.

## Layout

| path | content |
|---|---|
| `paper/` | the manuscript (version 4): `note.tex`, `note.pdf` (compiled with Tectonic), `references.bib` |
| `BoxFamily.lean`, `BoxFamily/` | the Lean package |
| `lakefile.toml`, `lake-manifest.json`, `lean-toolchain` | build configuration, all dependencies pinned |
| `upstream/`, `fidelity/` | see the previous section |
| `checks/`, `certxiv.json` | the Python checks |
| `supplement/` | programs, data and outputs of the experiment, unchanged since version 1, with `README.md` and `CORRECTIONS.md` |
| `logs/` | transcripts of the present version, written by `tools/replay.sh`; `logs/history/` has earlier ones |
| `SOURCES.md` | for every cited work: version, address, SHA-256, and the place of each attributed statement |

`tools/replay.sh` rewrites `logs/` (it needs the dependencies of `fidelity/` and takes several minutes); afterwards
`python3 checks/verify_4_sources_and_logs.py` compares the transcripts with the files.

The experiment was first published in the archive
[math-experiments, experiment 002](https://math-experiments.bernhard.im/experiments/002/); `supplement/README.md` names the commit
from which the supplement was copied.
