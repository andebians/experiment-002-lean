import BoxFamily

/-!
# Axiom audit

Building this file prints, for each main statement, the axioms its proof depends on.  The output
of a recorded run is `logs/03_axioms.txt`; for every statement listed below it is
`[propext, Classical.choice, Quot.sound]`, the three standard axioms of Lean 4 and Mathlib, and
`checks/verify_4_sources_and_logs.py` checks this.  No other axiom occurs; in particular
`Lean.ofReduceBool`, which `native_decide` would add, does not.
-/

-- The results of the paper as restated in `BoxFamily.lean`
#print axioms BoxFamily.Paper.theorem_2_1
#print axioms BoxFamily.Paper.exactly_two_minimizers
#print axioms BoxFamily.Paper.example_282_squarefree
#print axioms BoxFamily.Paper.example_282_exactly_two
#print axioms BoxFamily.Paper.minimum_surface_box_unique_false

-- The proofs in `BoxFamily/Core.lean` and `BoxFamily/Main.lean`
#print axioms BoxFamily.chk_all
#print axioms BoxFamily.minimality
#print axioms BoxFamily.special_tie
#print axioms BoxFamily.exactly_two_perm
#print axioms BoxFamily.exactly_two
#print axioms BoxFamily.main_theorem
#print axioms BoxFamily.not_unique
#print axioms BoxFamily.vol_squarefree
#print axioms BoxFamily.not_unique_282
#print axioms BoxFamily.minimum_surface_box_unique_false
#print axioms BoxFamily.repo_statement_false

-- The statements, as elaborated
#check @BoxFamily.Paper.theorem_2_1
#check @BoxFamily.Paper.example_282_exactly_two
#check @BoxFamily.Paper.minimum_surface_box_unique_false
#check @BoxFamily.Spec.MinimumSurfaceBoxUnique
