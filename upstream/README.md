# Upstream statement file

`IntegralBoxUniqueness.lean.txt` is a byte-identical copy of
`FormalConjectures/Arxiv/2602.02349/IntegralBoxUniqueness.lean` in
[google-deepmind/formal-conjectures](https://github.com/google-deepmind/formal-conjectures) at
commit `599cfdfc8758de33186b134b3da34563305b7e9c` (git blob
`366f0f33f3971cdbb24b1b813683383cbdb4eb57`, SHA-256
`2f328778d00b9df53407d3bcd4a9143fd5b178c2799bf76f8e2195b385b40f01`). Its open problem
`minimum_surface_box_unique` is stated with a placeholder proof (`sorry`), as is usual in that
repository. The copy is reference data: it is not compiled, hence the extension `.txt`, and only
its definitions and the statement of `minimum_surface_box_unique` are used; they are compared with
`../BoxFamily/Spec.lean` by `../checks/verify_1_spec_copy.py`. `LICENSE` is the licence of that
repository (Apache License 2.0), under which the copy and the excerpt in `../BoxFamily/Spec.lean`
are used.

Compare with the original: in a clone of formal-conjectures,
`git rev-parse 599cfdfc8758de33186b134b3da34563305b7e9c:FormalConjectures/Arxiv/2602.02349/IntegralBoxUniqueness.lean`
prints the blob id above, and `git hash-object upstream/IntegralBoxUniqueness.lean.txt` in this
repository prints the same.
