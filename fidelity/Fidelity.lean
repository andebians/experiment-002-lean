import BoxFamily
import FormalConjectures.Arxiv.«2602.02349».IntegralBoxUniqueness

/-!
# Fidelity check: the copied definitions are those of the Formal Conjectures package

The replayed library `BoxFamily` (one directory up) states its results with the definitions in
`BoxFamily/Spec.lean`, a verbatim copy of the definitions in
`FormalConjectures/Arxiv/2602.02349/IntegralBoxUniqueness.lean` of
google-deepmind/formal-conjectures at commit 599cfdfc8758de33186b134b3da34563305b7e9c.

This file imports both that library and the pinned Formal Conjectures file itself, and checks in
the kernel

* that each copied definition is definitionally equal to the definition of the package
  (`sideTuple_eq`, `halfSurfaceArea_eq`, `isAdmissible_eq`, `isMinimizer_eq`, all by `rfl`), and
  that `BoxFamily.Spec.MinimumSurfaceBoxUnique` is the type of the package's theorem
  `Arxiv.«2602.02349».minimum_surface_box_unique` (`statement_eq`, by `rfl`);
* the main results restated with the package's own names `Arxiv.«2602.02349».SideTuple` and
  `Arxiv.«2602.02349».IsMinimizer` (`main_theorem`, `exactly_two`, `not_unique_282`,
  `example_282_exactly_two`), and the negation of the type of
  `Arxiv.«2602.02349».minimum_surface_box_unique` (`repo_statement_false`).  Only the type of that
  theorem is used, not its proof (a placeholder upstream).

The proofs are the proofs of `BoxFamily`, transported along these definitional equalities.
-/

open Arxiv.«2602.02349»

namespace Fidelity

/- ### The copied definitions agree with the package's definitions -/

theorem sideTuple_eq : @BoxFamily.Spec.SideTuple = @Arxiv.«2602.02349».SideTuple := rfl

theorem halfSurfaceArea_eq :
    @BoxFamily.Spec.halfSurfaceArea = @Arxiv.«2602.02349».halfSurfaceArea := rfl

theorem isAdmissible_eq : @BoxFamily.Spec.IsAdmissible = @Arxiv.«2602.02349».IsAdmissible := rfl

theorem isMinimizer_eq : @BoxFamily.Spec.IsMinimizer = @Arxiv.«2602.02349».IsMinimizer := rfl

theorem statement_eq :
    BoxFamily.Spec.MinimumSurfaceBoxUnique
      = type_of% @Arxiv.«2602.02349».minimum_surface_box_unique := rfl

/- ### The main results with the package's own definitions -/

/-- `BoxFamily.main_theorem` (Theorem 2.1 of the paper), stated with `Arxiv.«2602.02349».SideTuple`
and `Arxiv.«2602.02349».IsMinimizer`. -/
theorem main_theorem {s u : ℤ} (hs : 1 ≤ s) (h1 : -494 * s ≤ 100 * u) (h2 : 100 * u ≤ 96 * s)
    {p11 p12 p13 p21 p22 p23 p31 p32 p33 : ℕ}
    (e11 : (p11 : ℤ) = 1367 * s + 59 * u) (e12 : (p12 : ℤ) = 277 * s + u)
    (e13 : (p13 : ℤ) = 87 * s - u) (e21 : (p21 : ℤ) = 107 * s - u)
    (e22 : (p22 : ℤ) = 1877 * s + 65 * u) (e23 : (p23 : ℤ) = 193 * s + u)
    (e31 : (p31 : ℤ) = 238 * s + u) (e32 : (p32 : ℤ) = 61 * s - u)
    (e33 : (p33 : ℤ) = 2273 * s + 71 * u)
    (q11 : p11.Prime) (q12 : p12.Prime) (q13 : p13.Prime) (q21 : p21.Prime) (q22 : p22.Prime)
    (q23 : p23.Prime) (q31 : p31.Prime) (q32 : p32.Prime) (q33 : p33.Prime) :
    Squarefree (p11 * p12 * p13 * p21 * p22 * p23 * p31 * p32 * p33) ∧
    ∃ dR dC : SideTuple (p11 * p12 * p13 * p21 * p22 * p23 * p31 * p32 * p33) 3,
      dR ≠ dC ∧
      BoxFamily.Perm3 (dR 0) (dR 1) (dR 2) (p11 * p12 * p13) (p21 * p22 * p23) (p31 * p32 * p33) ∧
      BoxFamily.Perm3 (dC 0) (dC 1) (dC 2) (p11 * p21 * p31) (p12 * p22 * p32) (p13 * p23 * p33) ∧
      ∀ d, IsMinimizer d ↔ (d = dR ∨ d = dC) :=
  BoxFamily.main_theorem hs h1 h2 e11 e12 e13 e21 e22 e23 e31 e32 e33
    q11 q12 q13 q21 q22 q23 q31 q32 q33

/-- `BoxFamily.exactly_two`, stated with the package's definitions. -/
theorem exactly_two {s u : ℤ} (hs : 1 ≤ s) (h1 : -494 * s ≤ 100 * u) (h2 : 100 * u ≤ 96 * s)
    (hp : ∀ p ∈ BoxFamily.vals s u BoxFamily.forms, p.Prime) :
    ∃ dR dC : SideTuple (BoxFamily.vol s u) 3, dR ≠ dC ∧ ∀ d, IsMinimizer d ↔ (d = dR ∨ d = dC) :=
  BoxFamily.exactly_two hs h1 h2 hp

/-- `BoxFamily.not_unique_282`, stated with the package's definitions. -/
theorem not_unique_282 :
    ¬ ∃! d : SideTuple 436562491500608696898589560250102453026438043 3, IsMinimizer d :=
  BoxFamily.not_unique_282

/-- `BoxFamily.Paper.example_282_exactly_two`, stated with the package's definitions. -/
theorem example_282_exactly_two :
    ∃ dR dC : SideTuple 436562491500608696898589560250102453026438043 3,
      dR ≠ dC ∧ ∀ d, IsMinimizer d ↔ (d = dR ∨ d = dC) :=
  BoxFamily.Paper.example_282_exactly_two

/-- The type of the package's theorem `Arxiv.«2602.02349».minimum_surface_box_unique` is false.
Only its type is used, not its proof. -/
theorem repo_statement_false : ¬ type_of% @Arxiv.«2602.02349».minimum_surface_box_unique :=
  BoxFamily.repo_statement_false

end Fidelity

-- The axioms of these statements (recorded in logs/06_fidelity_build.txt)
#print axioms Fidelity.sideTuple_eq
#print axioms Fidelity.halfSurfaceArea_eq
#print axioms Fidelity.isAdmissible_eq
#print axioms Fidelity.isMinimizer_eq
#print axioms Fidelity.statement_eq
#print axioms Fidelity.main_theorem
#print axioms Fidelity.exactly_two
#print axioms Fidelity.not_unique_282
#print axioms Fidelity.example_282_exactly_two
#print axioms Fidelity.repo_statement_false

-- The statements as elaborated, with full names (recorded in logs/06_fidelity_build.txt and
-- compared with the expected definitions by checks/verify_4_sources_and_logs.py)
set_option pp.fullNames true in
#check @Fidelity.sideTuple_eq
set_option pp.fullNames true in
#check @Fidelity.halfSurfaceArea_eq
set_option pp.fullNames true in
#check @Fidelity.isAdmissible_eq
set_option pp.fullNames true in
#check @Fidelity.isMinimizer_eq
set_option pp.fullNames true in
#check @Fidelity.statement_eq
set_option pp.fullNames true in
#check @Fidelity.main_theorem
set_option pp.fullNames true in
#check @Fidelity.exactly_two
set_option pp.fullNames true in
#check @Fidelity.not_unique_282
set_option pp.fullNames true in
#check @Fidelity.example_282_exactly_two
set_option pp.fullNames true in
#check @Fidelity.repo_statement_false
