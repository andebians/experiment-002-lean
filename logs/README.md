# Transcripts

Written by `tools/replay.sh` (one run, on the machine named in `01_environment.txt`); absolute
paths of that machine are replaced by `<repo>` and `~`. Each file starts with the command and,
on the next line, the digest of the input files (`inputs: ...`, the SHA-256 of the list of
checksums in `01_environment.txt`), and ends with its exit status and wall time;
`08_python_checks.txt` records command and digest for each of its six runs.

| file | content |
|---|---|
| `01_environment.txt` | date, system, Lean/Lake/Python versions, the SHA-256 of every input file of the repository at the time of the run, and the digest of that list at the start and at the end of the run |
| `02_lake_build.txt` | `lake build` after removing the package's build directory: the five modules of the package are compiled from source (Mathlib and the other dependencies come from the Mathlib build cache); includes the `#print axioms` output of `BoxFamily/Audit.lean` |
| `03_axioms.txt` | `lake env lean BoxFamily/Audit.lean`: the axioms of each main statement, and the statements as elaborated |
| `04_leanchecker.txt` | `leanchecker` on the five modules of the package: the kernel checks every declaration of the package once more, from the compiled files |
| `05_leanchecker_fresh.txt` | `leanchecker --fresh BoxFamily`: the kernel replays the package and every module it imports (Lean core, Batteries and the Mathlib modules used) from scratch |
| `06_fidelity_build.txt` | `lake build` in `fidelity/`: the definitional equalities with the Formal Conjectures package and the restated results, with their axioms and, printed by `#check` with full names, as elaborated |
| `07_fidelity_leanchecker.txt` | `leanchecker` on the module `Fidelity` and on the Formal Conjectures statement file |
| `08_python_checks.txt` | `checks/verify_1_spec_copy.py`, `checks/verify_2_supplement.py`, `checks/verify_3_search_counts.py`, the latter with the argument 200000, `checks/verify_5_roberts_example.py`, and `checks/verify_6_recurrence.py` |

`checks/verify_4_sources_and_logs.py` checks that `01_environment.txt` lists exactly the input
files of the repository (all files except `logs/`, Markdown files, and hidden files and
directories other than `.gitignore`) with their current checksums; that every transcript records
the digest of this list, and that it was the same at the end of the run, so that all transcripts
come from one run on exactly the present files; that every other transcript starts with the
command that `tools/replay.sh` runs for it and records success; and that the statements printed
by `#check` in `03_axioms.txt` and `06_fidelity_build.txt` are the expected ones.

`history/2026-12-10/` contains, unchanged, the transcripts of 10 December 2026 that belong to manuscript versions 2 and 3
(commit `8ae8031ac35f59c8314493046861984b71d03375`). Their digests refer to the files of that commit and not to the present ones;
no script reads them.
