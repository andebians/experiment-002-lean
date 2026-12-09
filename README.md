# Experiment 002 Lean replay

Run lake build with Lean 4.33.1 and the dependencies pinned in the Lake manifest. The root module imports the proofs and the axiom audit. BoxFamily.main_theorem covers the two minimizers and squarefreeness when the nine specified forms are prime. BoxFamily.minimum_surface_box_unique_false provides a concrete refutation of uniqueness. The infinitude and counting results are proved in the manuscript by applying a theorem about linear equations in primes.

The Lean files are copied unchanged from https://github.com/andebians/math-experiments/tree/main/experiments/002/lean at source revision 0fa68d6e1923998b9ceea402be69581bb25a891e2b9e91d68c8d35d8f2126a14. The project imports the pinned Formal Conjectures definitions. Its upstream open-problem declaration has a placeholder proof. The local refutation refers to the type of that declaration only and has no proof dependency on it. See the original experiment for verification logs and computational data.
