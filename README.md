# Experiment 002: replay repository (version 2)

This repository accompanies the manuscript *Infinitely Many Squarefree Volumes with Nonunique
Minimum-Surface Integral Boxes* (certXiv:2612.00057). It holds everything a reader or the certXiv
replay needs to check the formal and the computational claims of the manuscript: the Lean 4
package, the complete computational supplement of the experiment, the manuscript source, and
recorded transcripts of every check.

## What certXiv replays

- **Lean (TCB-0).** `lake build` of the package in the top directory (Lean 4.33.1, Mathlib
  v4.33.1 = `0df444a360eaa60ab8c11dca51a86af692955474`, the revision that Formal Conjectures pins).
  The build compiles `BoxFamily.lean`, `BoxFamily/Spec.lean`, `BoxFamily/Core.lean`,
  `BoxFamily/Main.lean` and `BoxFamily/Audit.lean`. The project `fidelity/` (see below) is not
  part of the replay; its transcripts are in `logs/`.
- **Python (listed in `certxiv.json`, standard library only, no network, nothing written):**

  | script | what it checks | time on a laptop |
  |---|---|---|
  | `checks/verify_1_spec_copy.py` | `BoxFamily/Spec.lean` copies the definitions of the Formal Conjectures statement file byte for byte; the copy in `upstream/` has the git blob id of that file at the pinned commit | < 1 s |
  | `checks/verify_2_supplement.py` | runs the experiment's verifier `supplement/code/verify.py` (47 exact checks: identities, Table 1, local conditions, the coefficient certificate and the Sturm certificates, the member (282,−275) and the search behind its least volume, the published examples, the lifting lemma on small cases) and the certificate check `supplement/code/prop43_certificate.py`; compares the Lean statement and the table of SHA-256 checksums printed in `paper/note.tex` with the Lean files; checks the files of `supplement/` against the archive's checksums in `supplement/SHA256SUMS.archive` | 1 s |
  | `checks/verify_3_search_counts.py` | recomputes, independently of the experiment's programs, the 206 members of the family with s ≤ 40000 (point for point against `supplement/data/family_members_s_le_40000.txt`) and the heuristic estimate of Section 5 (𝔖 ≈ 2727, about 221 expected members); with the argument `200000` also the count 2219 for s ≤ 200000 (about 90 s, not run by certXiv) | 4 s |
  | `checks/verify_4_sources_and_logs.py` | scans the Lean files for `sorry`, `axiom`, `native_decide`, `ofReduceBool` and similar; checks that the transcripts in `logs/` come from one run on exactly the files of this repository (the SHA-256 of every input file, and in every transcript the digest of that list, the same at the start and at the end of the run), that each records the command `tools/replay.sh` runs for it, and that they record success: build without warnings in which every module of the package is compiled, axioms of every main statement exactly `propext`, `Classical.choice`, `Quot.sound`, the main statements as elaborated (with the definitions of `BoxFamily.Spec`), kernel replay by `leanchecker` (also `--fresh`), the build of `fidelity/` and its equalities as elaborated, the Python checks | < 1 s |
  | `checks/verify_5_roberts_example.py` | recomputes the example of J. Roberts cited in Section 8: the factorisation of its volume 218877193308559788381, that no cube t³ with t > 1 divides it and that it is not squarefree, and, by enumerating its 384 divisors, that exactly the two 3-boxes stated there have the least half-surface | < 1 s |

**Scope.** In this replay the kernel checks what the package proves (next section): Theorem 2.1,
that the volume of Example 2.4 is squarefree and has exactly two minimal 3-boxes, and the
negation of the statement `minimum_surface_box_unique`, all for the definitions copied into
`BoxFamily/Spec.lean`. That the copies are the definitions of Formal Conjectures is checked byte
for byte by `checks/verify_1_spec_copy.py`, and in the kernel by `fidelity/`, outside the replay.
Not formalised: Theorem 2.2 and Corollary 2.3 (infinitely many such volumes; they rest on the
linear-forms theorem for primes), Lemma 6.1 and Corollary 6.2 (higher dimensions), the explicit
boxes of Example 2.4 and that its volume is the least of the family, Remark 5.2, and the
observations of Section 8. The Python checks recompute the finite computations among these,
outside the kernel.

## What is proved in Lean

To check what is proved it suffices to read `BoxFamily/Spec.lean` (the definitions),
`BoxFamily.lean` (the statements) and the four definitions from the other files that these
statements use: `BoxFamily.Perm3`, `BoxFamily.vals` and `BoxFamily.vol` in `BoxFamily/Main.lean`,
and `BoxFamily.forms` in `BoxFamily/Core.lean`.

| Lean name (in `BoxFamily.lean`) | manuscript |
|---|---|
| `BoxFamily.Paper.theorem_2_1` | Theorem 2.1 (the family: squarefree volume, exactly two minimal 3-boxes, the row box and the column box) |
| `BoxFamily.Paper.exactly_two_minimizers` | Theorem 2.1 without naming the minimisers |
| `BoxFamily.Paper.example_282_squarefree`, `BoxFamily.Paper.example_282_exactly_two` | Example 2.4, the member (282, −275): its volume 436562491500608696898589560250102453026438043 is squarefree and has exactly two minimal 3-boxes (the explicit boxes, and that this is the least volume of the family, are computations and not formalised) |
| `BoxFamily.Paper.minimum_surface_box_unique_false` | the statement `minimum_surface_box_unique` of Formal Conjectures is false (for the copied definitions; `fidelity/` states it for the theorem of Formal Conjectures itself) |

The proofs are in `BoxFamily/Core.lean` (the coefficient comparison for all 3⁹ distributions of
the nine values, checked by the kernel with `decide +kernel`, theorem `chk_all`) and
`BoxFamily/Main.lean`. What is not formalised is listed under **Scope** above.

## The definitions: copied from Formal Conjectures, checked against it

The statement uses the definitions `SideTuple`, `halfSurfaceArea`, `IsAdmissible` and
`IsMinimizer` of `FormalConjectures/Arxiv/2602.02349/IntegralBoxUniqueness.lean` in
[google-deepmind/formal-conjectures](https://github.com/google-deepmind/formal-conjectures) at
commit `599cfdfc8758de33186b134b3da34563305b7e9c`. Importing that file pulls in the utility
library of Formal Conjectures, 281 further modules that have to be compiled from source. The
certXiv replay of version 1 was cancelled without a result and without a recorded reason, most
likely because this does not fit in the ten minutes that certXiv allows for the build. Version 2
therefore

- keeps a byte-identical copy of the upstream file in `upstream/IntegralBoxUniqueness.lean.txt`
  as reference data (licence `upstream/LICENSE`, Apache 2.0). As usual in Formal Conjectures, the
  file states its open problem with a placeholder proof (`sorry`). The copy is not compiled,
  hence the extension `.txt`; only its definitions and the statement of
  `minimum_surface_box_unique` are used,
- copies the definitions verbatim into `BoxFamily/Spec.lean` and records there the body of that
  statement as `MinimumSurfaceBoxUnique` (both compared with the copy by
  `checks/verify_1_spec_copy.py`), and
- checks in the kernel, in the separate Lake project `fidelity/`, that the copies are
  definitionally equal to the definitions of the Formal Conjectures package (`rfl`), that
  `BoxFamily.Spec.MinimumSurfaceBoxUnique` is the type of the upstream theorem
  `minimum_surface_box_unique`, and that the main results hold with the definitions of the
  Formal Conjectures package itself (`fidelity/Fidelity.lean`). This project imports the pinned Formal Conjectures file
  itself; it is not part of the certXiv replay (it has no `lean-toolchain` of its own), and its
  build and kernel replay are recorded in `logs/06_fidelity_build.txt` and
  `logs/07_fidelity_leanchecker.txt`.

The proofs in `BoxFamily/Core.lean` and `BoxFamily/Main.lean` are those of version 1; only their
imports (Mathlib modules instead of `import Mathlib` and the Formal Conjectures file), the opened
namespace and some comments changed.

## Layout

| path | content |
|---|---|
| `BoxFamily.lean`, `BoxFamily/` | the Lean package (see above) |
| `lakefile.toml`, `lake-manifest.json`, `lean-toolchain` | build configuration, all dependencies pinned |
| `upstream/` | byte-identical copy of the Formal Conjectures statement file and its licence |
| `fidelity/` | Lake project checking the copied definitions against the Formal Conjectures package |
| `checks/` | the five Python checks run by certXiv |
| `certxiv.json` | tells certXiv which checks to run |
| `supplement/` | the computational supplement of the experiment, unchanged: `code/` (verifier, certificate program, the search programs in C and Python, the independent recheck), `certificates/`, `data/` (search outputs, including the exhaustive search up to 10¹¹ and, at its end, a two-line summary of its comparison with the naive program `code/search/naive3.c`), `logs/`; see `supplement/README.md` |
| `paper/note.tex`, `paper/note.pdf`, `paper/references.bib` | the manuscript (version 2): LaTeX source (compiled with Tectonic), PDF, and its references as BibTeX for certXiv's reference check |
| `logs/` | transcripts of the run of `tools/replay.sh`; see `logs/README.md` |
| `tools/replay.sh` | writes the transcripts |
| `SOURCES.md` | for every cited work: the version cited, where to retrieve it, the SHA-256 of the retrieved file, and where each attributed statement is found; the corrections made in version 2 |

## This repository and the experiment archive

The experiment was first published in the archive
[math-experiments, experiment 002](https://math-experiments.bernhard.im/experiments/002/)
(source: [andebians/math-experiments](https://github.com/andebians/math-experiments), directory
`experiments/002`). This repository contains everything from that directory that the manuscript
relies on: `supplement/` is a copy of its `code/`, `certificates/`, `data/` and `logs/` at commit
`0fa68d6e1923998b9ceea402be69581bb25a891e2b9e91d68c8d35d8f2126a14` of the archive, identical file
for file (`supplement/SHA256SUMS.archive` holds the archive's checksums of these files). The
archive also has, and this repository does not: the HTML pages of the experiment (overview,
verification audit, novelty audit, theorem map, timeline), the reports of the audits of its
build script, and the Lean package in its earlier form, which imports the Formal Conjectures file
directly and has its own build logs (`lean/logs/`). Nothing the manuscript claims depends on these.

## Reproduce

With [elan](https://github.com/leanprover/elan) and Python 3:

    lake exe cache get        # Mathlib build cache
    lake build                # the package; ends with "Build completed successfully"
    python3 checks/verify_1_spec_copy.py
    python3 checks/verify_2_supplement.py
    python3 checks/verify_3_search_counts.py          # or: ... 200000
    python3 checks/verify_5_roberts_example.py
    (cd fidelity && lake exe cache get && lake build) # also compiles 281 modules of Formal Conjectures (several minutes)
    tools/replay.sh                                   # rewrites logs/, then:
    python3 checks/verify_4_sources_and_logs.py

The C programs of the searches are in `supplement/code/search/`; `supplement/README.md` gives
the commands.

## Versions

- Version 1 (commit `645033028cc36d90c00977ebbf3cac337c9fec2c`): the Lean package as in the
  archive, importing Formal Conjectures. Its certXiv replay was cancelled without a result.
- Version 2 (this version): definitions copied and checked as described above, statements of
  the manuscript collected in `BoxFamily.lean`, computational supplement, manuscript source,
  transcripts and the Python checks added.
