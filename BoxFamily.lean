import BoxFamily.Spec
import BoxFamily.Core
import BoxFamily.Main

/-!
# BoxFamily

Lean 4 package accompanying the manuscript *Infinitely many squarefree volumes with nonunique
minimum-surface integral boxes* (certXiv:2612.00057).

* `BoxFamily/Spec.lean`: the definitions `SideTuple`, `halfSurfaceArea`, `IsAdmissible` and
  `IsMinimizer` of `FormalConjectures/Arxiv/2602.02349/IntegralBoxUniqueness.lean`
  (google-deepmind/formal-conjectures, commit 599cfdfc8758de33186b134b3da34563305b7e9c), copied
  verbatim, and the proposition `MinimumSurfaceBoxUnique`, whose body is the statement of that
  file's open problem `minimum_surface_box_unique`.
* `BoxFamily/Core.lean`: the coefficient comparison checked by the kernel for all `3^9`
  distributions of the nine values over three sides (`chk_all`) and its consequence
  `minimality`.
* `BoxFamily/Main.lean`: the passage to the definitions of `BoxFamily/Spec.lean` and the proofs of
  the statements below.
* `BoxFamily/Audit.lean`: `#print axioms` for the statements below and the main lemmas.

This file restates the formalised results of the manuscript in one place.  Each proof refers to
the theorem of `BoxFamily/Main.lean` that proves it.  To check what is proved it suffices to read
`BoxFamily/Spec.lean`, this file, and the four definitions from the other files that the
statements below use: `BoxFamily.Perm3`, `BoxFamily.vals` and `BoxFamily.vol` in
`BoxFamily/Main.lean`, and `BoxFamily.forms` in `BoxFamily/Core.lean`.
-/

namespace BoxFamily.Paper

open BoxFamily.Spec

/-- **Theorem 2.1 of the manuscript.**  Let `s ≥ 1` and `u` be integers with
`-4.94 s ≤ u ≤ 0.96 s`, and suppose that the nine values

```
1367 s + 59 u    277 s + u       87 s - u
 107 s - u      1877 s + 65 u   193 s + u
 238 s + u        61 s - u     2273 s + 71 u
```

are prime numbers `p11, …, p33`.  Then their product `n` is squarefree, and among the sorted
triples of positive integers with product `n` exactly two have the least half-surface
(`IsMinimizer` in dimension 3): the sorted triple of the row products `p11 p12 p13`,
`p21 p22 p23`, `p31 p32 p33` and the sorted triple of the column products `p11 p21 p31`,
`p12 p22 p32`, `p13 p23 p33`, which are different. -/
theorem theorem_2_1 {s u : ℤ} (hs : 1 ≤ s) (h1 : -494 * s ≤ 100 * u) (h2 : 100 * u ≤ 96 * s)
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
      Perm3 (dR 0) (dR 1) (dR 2) (p11 * p12 * p13) (p21 * p22 * p23) (p31 * p32 * p33) ∧
      Perm3 (dC 0) (dC 1) (dC 2) (p11 * p21 * p31) (p12 * p22 * p32) (p13 * p23 * p33) ∧
      ∀ d, IsMinimizer d ↔ (d = dR ∨ d = dC) :=
  BoxFamily.main_theorem hs h1 h2 e11 e12 e13 e21 e22 e23 e31 e32 e33
    q11 q12 q13 q21 q22 q23 q31 q32 q33

/-- Theorem 2.1 without naming the two minimisers: with the values `vals s u forms` of the nine
forms and their product `vol s u`, if the nine values are prime then `vol s u` has exactly two
minimising sorted triples. -/
theorem exactly_two_minimizers {s u : ℤ} (hs : 1 ≤ s) (h1 : -494 * s ≤ 100 * u)
    (h2 : 100 * u ≤ 96 * s) (hp : ∀ p ∈ vals s u forms, p.Prime) :
    ∃ dR dC : SideTuple (vol s u) 3, dR ≠ dC ∧ ∀ d, IsMinimizer d ↔ (d = dR ∨ d = dC) :=
  BoxFamily.exactly_two hs h1 h2 hp

/-- The member `(s, u) = (282, -275)` of the family (Example 2.4 of the manuscript): its volume
`436562491500608696898589560250102453026438043` is squarefree. -/
theorem example_282_squarefree :
    Squarefree 436562491500608696898589560250102453026438043 := by
  rw [← BoxFamily.vol_282]
  exact BoxFamily.vol_squarefree (by norm_num) (by norm_num) (by norm_num) BoxFamily.primes_282

/-- The volume `436562491500608696898589560250102453026438043` has exactly two minimising sorted
triples in dimension 3. -/
theorem example_282_exactly_two :
    ∃ dR dC : SideTuple 436562491500608696898589560250102453026438043 3,
      dR ≠ dC ∧ ∀ d, IsMinimizer d ↔ (d = dR ∨ d = dC) := by
  rw [← BoxFamily.vol_282]
  exact BoxFamily.exactly_two (by norm_num) (by norm_num) (by norm_num) BoxFamily.primes_282

/-- The statement `minimum_surface_box_unique` of the Formal Conjectures file is false: its
body, recorded as `MinimumSurfaceBoxUnique` in `BoxFamily/Spec.lean`, fails for the volume
`436562491500608696898589560250102453026438043` and `k = 3`. -/
theorem minimum_surface_box_unique_false : ¬ MinimumSurfaceBoxUnique :=
  BoxFamily.repo_statement_false

end BoxFamily.Paper
