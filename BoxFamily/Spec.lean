/-
Copyright 2026 The Formal Conjectures Authors.
Modified in 2026 for the repository andebians/experiment-002-lean: the module docstring below
says what was taken from the original file and what was changed.

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    https://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
-/
import Mathlib.Algebra.BigOperators.Group.Finset.Defs
import Mathlib.Data.Fintype.Pi

/-!
# The definitions of the Formal Conjectures statement, copied verbatim

Source: google-deepmind/formal-conjectures, commit 599cfdfc8758de33186b134b3da34563305b7e9c,
file `FormalConjectures/Arxiv/2602.02349/IntegralBoxUniqueness.lean`
(git blob 366f0f33f3971cdbb24b1b813683383cbdb4eb57; a byte-identical copy is
`upstream/IntegralBoxUniqueness.lean.txt` in this repository, kept as reference data for the
check below and not part of this package, hence the extension `.txt`; `upstream/LICENSE` is the
licence of that repository).

The block between the two markers below is a contiguous, unmodified excerpt of that file: the
definitions `SideTuple`, `halfSurfaceArea`, `IsAdmissible` and `IsMinimizer` and their two
`Decidable` instances, with their docstrings.  `checks/verify_1_spec_copy.py` checks this byte
for byte.  The only changes are outside the excerpt: the namespace is `BoxFamily.Spec` instead of
`Arxiv.«2602.02349»`, the imports are Mathlib modules instead of `FormalConjecturesUtil` (which
builds 281 further modules of that repository from source), and the open statement
`minimum_surface_box_unique` (stated upstream as a theorem with a placeholder proof) is recorded
as the proposition `MinimumSurfaceBoxUnique`, whose body is the upstream statement verbatim.

That these copies agree with the definitions of the Formal Conjectures package itself is checked
by the Lean kernel in the separate project `fidelity/` (theorems `Fidelity.*`), which imports
both this library and the pinned Formal Conjectures file.
-/

namespace BoxFamily.Spec

-- BEGIN VERBATIM EXCERPT (FormalConjectures/Arxiv/2602.02349/IntegralBoxUniqueness.lean)
/-- A finite domain containing every positive integer edge tuple of volume $n$. -/
abbrev SideTuple (n k : ℕ) := Fin k → Fin (n + 1)

/-- Half the surface of a box is the sum of the products of all but one of its edges. -/
def halfSurfaceArea {n k : ℕ} (d : SideTuple n k) : ℕ :=
  ∑ i : Fin k, ∏ j ∈ Finset.univ.erase i, (d j : ℕ)

/-- Admissible edge tuples are positive, sorted, and have product exactly the given volume. -/
def IsAdmissible {n k : ℕ} (d : SideTuple n k) : Prop :=
  (∀ i, 0 < (d i : ℕ)) ∧ Monotone d ∧ (∏ i, (d i : ℕ)) = n

instance {n k : ℕ} (d : SideTuple n k) : Decidable (IsAdmissible d) := by
  unfold IsAdmissible Monotone
  infer_instance

/-- An admissible tuple minimizes the surface among every admissible tuple of the same volume. -/
def IsMinimizer {n k : ℕ} (d : SideTuple n k) : Prop :=
  IsAdmissible d ∧
    ∀ e : SideTuple n k, IsAdmissible e → halfSurfaceArea d ≤ halfSurfaceArea e

instance {n k : ℕ} (d : SideTuple n k) : Decidable (IsMinimizer d) := by
  unfold IsMinimizer
  infer_instance
-- END VERBATIM EXCERPT

/-- The proposition that the upstream file states, with a placeholder proof, as the theorem
`Arxiv.«2602.02349».minimum_surface_box_unique` (question of Rotgé and Tenenbaum): for every
positive volume and every dimension at least two the minimizing sorted tuple is unique.
The body after `:=` is the statement of that theorem, verbatim. -/
def MinimumSurfaceBoxUnique : Prop :=
    ∀ n : ℕ, 1 ≤ n → ∀ k : ℕ, 2 ≤ k → ∃! d : SideTuple n k, IsMinimizer d

end BoxFamily.Spec
