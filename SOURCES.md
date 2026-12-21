# Sources: where the attributions of the manuscript can be checked

**Recheck for version 4 (21 December 2026).** The rest of this file was written for version 2 and is kept as it was; section
numbers are the same in version 4, except that Theorem 5.1 no longer has parts (a) and (b), and that some attributions listed below are no longer made
in the text. On 21 December 2026 an instance of Claude Opus 5.6

- downloaded again RT (arXiv v1), TT25 (arXiv v4), GT10 (arXiv v2), GT12 (arXiv v4), GTZ12 (arXiv v5), GTZerr, the notes of Smith and
  Mostbauer with `ThreePrimes.lean`, `Lift.lean` and `Pruning.lean`, the PDF of Yu, and the Formal Conjectures file at the cited commit. All
  SHA-256 checksums are the ones given below;
- compared the attributions of version 4 with these texts and found all of them supported (Smith, Yu and Mostbauer read in full, the others at
  the places named below). Of Roberts only the Zenodo record was read again; its example is recomputed by `checks/verify_5_roberts_example.py`;
- compared the bibliographic data of RT, GT10, GT12, GTZ12 and TT25 with Crossref: no difference;
- found pull request #8687 still open and unmerged at the same head commit, and no later commits in the repositories of Smith and Mostbauer. The
  Formal Conjectures file on `main` now differs from the cited commit in one line of a proof; the definitions and the open statement
  are the same. A further open pull request, #11012 (21 December 2026), proposes to record Smith's example there.

This file lists, for every work cited in `paper/note.tex` (version 2), the version that is cited,
where that version can be retrieved, and the place in it where each statement that the
manuscript attributes to it can be found. It was written for version 2 in answer to the AI review
of version 1 on certXiv, which could not check several attributions from registry metadata alone.

**How it was made.** Between 2026-12-09 23:47 UTC and 2026-12-10 00:27 UTC an instance of Claude
Opus 5.5 retrieved every cited work again at the cited version (HTTP GET only; GitHub through its
REST API and `raw.githubusercontent.com` at the pinned commits; Software Heritage through its
read-only API) and compared each attribution with the text. The retrieved files are not
redistributed here. Their SHA-256 checksums are given, so that a reader who downloads the same
address can confirm that it is the same document. Statements of the cited works are paraphrased.
On 10 December 2026 an independent review of version 2 by another instance led to two further
corrections, both recorded below: the wording of C2 for Mostbauer, Theorem 8, and the date of
Roberts' publication.
Section numbers (§) refer to the manuscript, version 2.

**Status.** *confirmed*: the source says this at the place given. *corrected*: version 1 said it
differently; version 2 has the corrected wording (list below). Nothing was found that the sources
do not support.

## Corrections made in version 2

| | version 1 | version 2 | source |
|---|---|---|---|
| C1 | §1, Yu's dimension lift: "if T > n is prime" | "if n ≥ 2 and T > n is prime" | Yu, Theorem 2(a) assumes k ≥ 2, n ≥ 2 and a prime T > n |
| C2 | §6: the explicit sufficient conditions for a given prime were attributed to Yu, Theorem 2(a), and to Mostbauer, Section 3 | Yu, Theorem 2(a), for primes T > n, with a condition for a given prime in his Remark 6; Mostbauer, Theorem 8, for primes T ∤ n under its condition (1), which holds for every prime T > n | Yu states Theorem 2(a) for T > n only; the condition for a given prime is in his Remark 6; Mostbauer's Theorem 8 assumes condition (1) |
| C3 | §1: the pull request "makes no statement about further examples" | its summary states that uniqueness fails in dimension k ≥ 3, and its proof treats k = 3 with one volume | description of pull request #8687 |
| C4 | reference GTZerr: title "Erratum for the inverse theorem …", address of a copy on a blog | exact title; the ancillary file of arXiv:1009.3998v4 | see GTZerr below |
| C5 | the statement on the use of AI was in the PDF of version 1 but not in the LaTeX source given to certXiv | `paper/note.tex` contains it | |

Locators were added in §1 and §6 for the statements attributed to Smith, Yu and Mostbauer.

## How certXiv's reference check sees these works

`paper/references.bib` was checked with certXiv's `POST /api/v1/audit` on 2026-12-10 (without
storing a result page): passed, 12 references, 7 verified, 5 unresolved, no mismatch.

| key | result | why |
|---|---|---|
| GT10, GT12, GTZ12, TT25, RT | verified against the right work (Crossref DOI) | |
| Yu, Roberts | verified against the right work (DataCite DOI, Zenodo) | |
| FC, PR, Smith, Mostbauer | unresolved | GitHub repositories and a pull request have no DOI |
| GTZerr | unresolved | the erratum has no DOI and no journal version |

In version 1 the check had matched four entries to wrong works by title similarity: FC to a paper
on Newton polygons and formal groups (doi:10.2307/2661381), GTZerr to GTZ12 itself, and Smith and
Mostbauer to RT. The entries of version 2 avoid this.

---

## RT: J. Rotgé and G. Tenenbaum, *On integral boxes of minimal surface*

- J. Number Theory **289** (2026), 85–95, doi:10.1016/j.jnt.2026.05.006; arXiv:2602.02349v1
  (2 February 2026; no later arXiv version). An author's version (7 pp., dated 23 July 2026, with a
  footnote identifying it as the journal article) is on Tenenbaum's home page; its numbering agrees
  with arXiv v1.
- Retrieved: `https://arxiv.org/pdf/2602.02349v1`, SHA-256
  `f98482e3e7cc62e0309514b170c5ddb8412faad4e6ac0cef65e571a6fbf95aee`;
  `https://tenenb.perso.math.cnrs.fr/PPP/on_integral_boxes.pdf`, SHA-256
  `24ee211cb8edfeee9eac44cacfeae3cc46c276280ed1f8b8dd6cfa12c8528fac`.

| manuscript | in the source | status |
|---|---|---|
| §1: estimates for the mean values of the edge lengths of a minimal box | abstract and §1 | confirmed |
| §1: after display (1.1): uniqueness for k = 2, not guaranteed in general, left open; numerical uniqueness for k ∈ {3, 4, 5} and n ≤ 10^8 | §1, the paragraph after (1.1), p. 1 (same paragraph in the author's version) | confirmed |
| §6, after Lemma 6.1: the comparison of E with E′ is the exchange argument of Lemma 2.1, with a factor m in place of a prime factor | §2, Lemma 2.1, p. 3 (exchange with the least prime factor); the use of a composite factor is the manuscript's own | confirmed |

## FC: Formal Conjectures, `google-deepmind/formal-conjectures`

- Commit `599cfdfc8758de33186b134b3da34563305b7e9c` (7 December 2026), file
  `FormalConjectures/Arxiv/2602.02349/IntegralBoxUniqueness.lean`: git blob
  `366f0f33f3971cdbb24b1b813683383cbdb4eb57`, 5569 bytes, SHA-256
  `2f328778d00b9df53407d3bcd4a9143fd5b178c2799bf76f8e2195b385b40f01`. A byte-identical copy is
  `upstream/IntegralBoxUniqueness.lean.txt` in this repository (Apache License 2.0).
- The file was added by pull request #8172 (merge commit `68215f45c891c8416df292bfa1c85b23c95a6146`,
  29 November 2026) and is unchanged at the cited commit and on `main` as of 2026-12-09 23:57 UTC.
- Software Heritage: the cited commit is not archived, but the file is, as
  `swh:1:cnt:366f0f33f3971cdbb24b1b813683383cbdb4eb57` (same SHA-256), at the same path in the
  archived revision `swh:1:rev:68215f45c891c8416df292bfa1c85b23c95a6146`.
- `lean-toolchain` at the commit: `leanprover/lean4:v4.33.1`; `lake-manifest.json` pins Mathlib at
  `0df444a360eaa60ab8c11dca51a86af692955474` (`v4.33.1`).

| manuscript | in the source | status |
|---|---|---|
| §1: uniqueness for all n ≥ 1, k ≥ 2 recorded as an open problem | theorem `minimum_surface_box_unique` (category research open), lines 134–142 | confirmed |
| §7: definitions `SideTuple`, `halfSurfaceArea`, `IsAdmissible`, `IsMinimizer`; the open statement | lines 46–63 and 139–142 | confirmed; checked byte for byte by `checks/verify_1_spec_copy.py` |
| §7: Lean 4.33.1 and Mathlib `0df444a3…` pinned by FC | `lean-toolchain`, `lake-manifest.json` | confirmed |

## PR: pull request #8687 to FC, by GitHub user `wiseguy325`

- `https://github.com/google-deepmind/formal-conjectures/pull/8687`, opened 2026-11-29 17:24:43 UTC;
  open and not merged when last read (2026-12-09 23:57 UTC). One commit,
  `6a0b90ddf975b5293955875b43f5c149cc1b8de9`, archived by Software Heritage as
  `swh:1:rev:6a0b90ddf975b5293955875b43f5c149cc1b8de9` (reachable as `refs/pull/8687/head` of the
  origin `https://github.com/google-deepmind/formal-conjectures`).
- Retrieved at that commit: `FormalConjectures/Arxiv/2602.02349/IntegralBoxUniqueness.lean`, SHA-256
  `04740bea816a3ec0a07ee9c70eb220cc69111b220b6511c0c48be787debc648c`
  (`swh:1:cnt:284dd9080ae9d629140ab7caed916065480a59c9`), and
  `FormalConjecturesForMathlib/NumberTheory/IntegralBox.lean`, SHA-256
  `207839d5a13319666f9a212b9b0bb2b9e35b0f87a37d85ccafd7aff4e39c65b0`.

| manuscript | in the source | status |
|---|---|---|
| §1: opened at 17:24 UTC on 29 November 2026; disproves the recorded statement in Lean with the squarefree volume N = 443·631·…·6299 | creation time; the PR's version of the file, lines 134–167 (the negation of `minimum_surface_box_unique`); N = 351643186705871067273690732127, the product of the nine primes | confirmed |
| §1: the two minimal boxes as products of the nine primes; row box and column box of the matrix printed in §1 | description (Summary) and the Lean boxes `d₁`, `d₂`; the matrix is the manuscript's own observation | confirmed |
| §1: does not say how the example was found; its summary states failure of uniqueness in dimension k ≥ 3, its proof treats k = 3 with one volume | description, Lean docstring and commit message | corrected (C3) |
| §1, "What is new": the squarefree example and the proof architecture (distributions of the nine primes, a size argument for unbalanced ones, a finite check of the balanced ones) | description, "Proof Overview", steps 1–3; Lean `IntegralBox.checkThreeWayBound`, `checkThreeWayBound_sound`, `halfSurface_ge_of_nine_primes` | confirmed |
| §8: N has exactly two minimal 3-boxes | the manuscript's own computation (`supplement/code/verify.py` [8]), consistent with the description | confirmed |

## Smith: R. Smith, `robertbsmith/integral-box-uniqueness`

- Repository created 2026-11-29 18:10:49 UTC, Apache License 2.0; cited at commit
  `cd46b1f1f74798360c37f30d2eee985f9af66460` (29 November 2026), the last of four commits (no later
  commits on 2026-12-09 23:58 UTC). Not archived by Software Heritage.
- Retrieved at that commit: `paper/note.pdf` (4 pp., "A counterexample to uniqueness of integral
  boxes of minimal surface"), SHA-256
  `c6989393f010d455dd83e0a938a2730f6be2fd662d465887d175013e34fc6ce6`; `paper/note.tex`, SHA-256
  `fdc395b1bf2b6bbb65dc7e2b2a348ad216de8cbd9bdd3346b2e9892d5205257a`;
  `IntegralBoxUniqueness/Counterexample.lean`, SHA-256
  `4e476bb94e7aa9bbfe9ba7ba68fa1194d4b9a493e284dba05f6f173af1aae5ed`;
  `IntegralBoxUniqueness/ThreePrimes.lean`, SHA-256
  `38020c1e958c2ce2250c1d3fe81613584c4bb2c4f6ec2d2790e497d2729ca890`.

| manuscript | in the source | status |
|---|---|---|
| §1: repository created at 18:10 UTC; n0 = 3232819590 = 2·3·5·7³·11·13⁴ with the minimal 3-boxes {1183, 1617, 1690} and {1274, 1365, 1859}; minimality proved in Lean | Theorem 1 (pp. 1–2) and §4 of the note; Lean `isMinimizer` in `Counterexample.lean` | confirmed |
| §1 and §8: an exhaustive search shows that n0 is the only volume up to 10^10 with more than one minimal 3-box | Proposition 2 (p. 2), by computation | confirmed |
| §1 and §8: a volume with more than one minimal 3-box has at least four distinct prime factors, proved in Lean | Proposition 4 (p. 3) and §4; Lean `four_primes` in `ThreePrimes.lean` | confirmed |

## Yu: Y. Yu, *Integral boxes of minimal surface are non-unique in every dimension k ≥ 3, for infinitely many volumes*

- Zenodo, version v2, doi:10.5281/zenodo.24889582 (DataCite: preprint, issued 6 December 2026;
  concept DOI 10.5281/zenodo.24886594). The PDF (9 pp.) is dated 5 December 2026.
- Retrieved: `https://zenodo.org/api/records/24889582/files/paper.pdf/content`, SHA-256
  `afa43cc2ca6082615f74a3ec5edd0ba5da0f685da7f15fac6073e24ccf3075f5`;
  `…/files/paper.tex/content`, SHA-256
  `b4cef1572805b59706e65c2b178425e53c3510d85d9a24db098a025e3fe7e3e7` (both match the MD5 sums
  published by Zenodo).

| manuscript | in the source | status |
|---|---|---|
| §1: found n0 independently, attributes priority to Smith | §1, p. 3 | confirmed |
| §1: a proof for n0 that can be checked by hand | Proposition 1 (§3) | confirmed |
| §1: dimension lift, if n ≥ 2 and T > n is prime | Theorem 2(a), p. 2 (k ≥ 2, n ≥ 2, T > n prime) | corrected (C1) |
| §1: scaling, t ∤ n prime with t ≥ F*_k(n) | Theorem 2(b), p. 2 (s*_k(n) there is F*_k(n) here) | confirmed |
| §1: for every k ≥ 3 infinitely many volumes with exactly two minimal k-boxes; for k = 3 the volumes t³n0 | Theorem 2 and its proof (p. 6) | confirmed |
| §1 and Corollary 2.3: the first open question of §6 (primitive examples), with the quoted phrase | §6, question 1, p. 8 | confirmed |
| §6: explicit sufficient condition for a given prime | Remark 6, p. 6 | corrected (C2) |
| §6: the least prime T ∤ n0 with two minimal 4-boxes for T·n0 is 1009 | §5, p. 8 | confirmed |
| §8, questions 1 and 2: the third and fourth questions of §6 | §6, questions 3 and 4, p. 9 | confirmed |

## Mostbauer: J. Mostbauer, `Julian-Mostbauer/integral-box-uniqueness-4d`

- Repository created 2026-12-07 11:41:28 UTC, Apache License 2.0; cited at commit
  `11096db37970516dd454959688fb46d07be59861` (7 December 2026), the last of three commits (no later
  commits on 2026-12-09 23:58 UTC). Not archived by Software Heritage.
- Retrieved at that commit: `paper/note.pdf` (6 pp., "Integral boxes of minimal surface in
  dimension four: the smallest counterexample to uniqueness"), SHA-256
  `bbf980f42f11a1db0b92b6c21756ce4dc1c6d77787d82edd71fa87f46f2909a2`; `paper/note.tex`, SHA-256
  `ae5e873dae1d4cf8055f24ce757ef6d2a8099d25a203f130610e7a2bc574e61f`;
  `lean/IntegralBox4D/Lift.lean`, SHA-256
  `6a044c5a35b87637ffc1c3186322a419908e3a296b89456a15579a8ea85bd90f`;
  `lean/IntegralBox4D/Pruning.lean`, SHA-256
  `dac7142fb062a8c9521c9805f85eb4c6c86672bb6d30cc6eeaeb828ea3b7af7d`;
  `lean/IntegralBox4D/Dim4.lean`, SHA-256
  `5613d38dd4619f0c47b00d5b3c338a382e0dcb3cd43bcc80cffc36b042383d50`.

| manuscript | in the source | status |
|---|---|---|
| §1: a dimension lift under an explicit sufficient condition that holds for every prime q > n | §3, Theorem 8 (p. 3), condition (1) | confirmed |
| §6: the lift of Theorem 8 is stated for primes T ∤ n under condition (1), which holds for every prime T > n | §3, Theorem 8 (p. 3), condition (1) | corrected (C2) |
| §1: 1009·n0 has exactly two minimal 4-boxes, as has q·n0 for every prime q ≥ 1000 | Theorem 2, p. 2 | confirmed |
| §1: the statement on 1009·n0 and the minimality of the lifted boxes for primes q > n are formalised | §6, p. 5; Lean `isMinimizer_iff`, `not_minimum_surface_box_unique_dim4` (`Dim4.lean`), `lift` (`Lift.lean`, line 58) | confirmed |
| §1: computer-assisted proof, relying on Smith's search, that 1009·n0 is least | Theorem 3, p. 2, and §5 | confirmed |
| §1: the pruning lemmas | §4: Lemmas 10, 11, Corollary 12 | confirmed |
| §1: for k = 3 the construction gives nothing beyond n0; a Lean comment records that only n0 is known in dimension 3 | paragraph after Theorem 3, p. 2; docstring of `ties_infinite`, `Lift.lean`, line 160 | confirmed |
| §6: Lemma 10 (a prime P with P ∣ v and P⁴ > v: every side divisible by P equals P) and the restriction lemma | Lemma 10, p. 3 (Lean `edge_eq_of_lt_pow`); Lemma 4, p. 2 | confirmed |
| §6: the exchange lemma with a factor m is part of the Lean development | §6, p. 5; Lean `exchange`, `Pruning.lean`, line 29 (hypotheses `2 ≤ m`, `m ∣ x`) | confirmed |
| §6: T·n0 has exactly two minimal 4-boxes for every prime T ≥ 1009, and no multiplier below 1009 does | Theorem 2 and Remark 9, p. 3 | confirmed |

## Roberts: J. Roberts, later example (cited in §8 of version 2)

- Zenodo record 25026287, *Kernel-Verified Lean 4.36 Disproof of Rotge & Tenenbaum's Integral Box
  Uniqueness Conjecture (arXiv:2602.02349)*, published 9 December 2026,
  doi:10.5281/zenodo.25026287 (concept DOI 10.5281/zenodo.25026283); GitHub repository
  `jrobert1430-cyber/rotge-tenenbaum-disproof`, created 2026-12-09, commit
  `f55327e7981cc6b518ec96fd2a4455cada21644a`; `RotgeTenenbaumDisproof.lean` there has SHA-256
  `51aee653cade4dde0d504319383407bab12a686fc08fc3e4a4d5627437de24f9`.
- It was published on 9 December 2026 (the Zenodo record was created at 22:44 UTC), after the work
  of 7–8 December on which version 1 rests; version 1 does not cite it. §8 states its volume and
  its two minimal 3-boxes; `checks/verify_5_roberts_example.py` recomputes both, by enumerating
  all 384 divisors.

## Hughes and RobertsAll (added in version 4)

Read on 21 December 2026: the Zenodo record 25087638 (version 5, 11 December 2026, T. B. Hughes), the README of
`mathdiscoveries/integral-box-uniqueness-refutation` at commit `d0998c79b83b647d0b427180da76ca6489923170`, and the README and
commit dates of `jrobert1430-cyber/rotge-tenenbaum-all-k-infinite` (first commit 2026-12-09 23:57 UTC; GitHub records the
creation of the repository on 2026-12-11 03:16 UTC). The Lean files of both were neither built nor read. Hughes's volume and
its two minimal boxes, and the single minimal box of one eighth of that volume, are recomputed by
`checks/verify_5_roberts_example.py`.

## GT10: B. Green and T. Tao, *Linear equations in primes*

- Ann. of Math. (2) **171** (2010), no. 3, 1753–1850, doi:10.4007/annals.2010.171.1753;
  arXiv:math/0606088v2.
- Retrieved: `https://arxiv.org/pdf/math/0606088v2`, SHA-256
  `4cc772cfa6f2f9fa2af82d07b6323669c8150ac1911e83a245cc667f956500f5`; the Annals PDF
  `https://annals.math.princeton.edu/wp-content/uploads/annals-v171-n3-p08-p.pdf`, SHA-256
  `ec126f9c9e189cc0308b83fb4f9f93c29a47d11ad875391aff4ce4c42aef1001`.

| manuscript | in the source (arXiv v2 page / Annals page) | status |
|---|---|---|
| §1: the theorem on linear equations in primes became unconditional through GT12 and GTZ12 | Main Theorem, conditional on GI(s) and MN(s) (p. 9 / p. 1763) | confirmed |
| §5: the local factors β_p; the convention Λ(b) = 0 for b ≤ 0 | (1.5)–(1.6) (p. 4 / p. 1756); p. 3 / p. 1755 | confirmed |
| §5, proof of Theorem 5.1: by Lemma 1.6 a system of t ≥ 2 pairwise non-proportional linear forms has finite complexity, at most t − 2 | Lemma 1.6 (p. 8 / p. 1761): complexity at most t − dim Ψ̇, and dim Ψ̇ ≥ 2 here | confirmed |
| §5: convergence and positivity of the singular series from Lemma 1.3 and the local hypothesis | Lemma 1.3 (p. 5 / p. 1757) | confirmed |
| Remark 5.2: the remark after Conjecture 1.4 | the remarks after (1.8) (p. 5 / p. 1758) | confirmed |

## GT12: B. Green and T. Tao, *The Möbius function is strongly orthogonal to nilsequences*

- Ann. of Math. (2) **175** (2012), no. 2, 541–566, doi:10.4007/annals.2012.175.2.3; arXiv:0807.1736v4.
  (The arXiv metadata of 0807.1736 carries an unrelated DOI; it is not used here.)
- Retrieved: `https://arxiv.org/pdf/0807.1736v4`, SHA-256
  `1983964ece08526e3ceca872c011d1fd6d95d689670e3715bcc6c3a20749d577`.
- §1: it proves the Möbius–nilsequences conjecture MN(s) of GT10 (abstract, introduction, Theorem
  1.1): confirmed.

## GTZ12: B. Green, T. Tao and T. Ziegler, *An inverse theorem for the Gowers U^{s+1}[N]-norm*

- Ann. of Math. (2) **176** (2012), no. 2, 1231–1372, doi:10.4007/annals.2012.176.2.11;
  arXiv:1009.3998 (v4 of 22 April 2024 carries the erratum as an ancillary file; v5 of 23 April 2026
  corrects the proof of Lemma 13.2).
- Retrieved: `https://arxiv.org/pdf/1009.3998v4`, SHA-256
  `e588651413b95ef318d5a55acca0cc1265bc81347b169919fe9d448d707bb004`;
  `https://arxiv.org/pdf/1009.3998v5`, SHA-256
  `24b5b74b1c4f31986bfc75955f8528e81753efc0c45bd99bc23fee58171a4711`.
- §1: the inverse conjecture GI(s) (Conjecture 1.2), proved as Theorem 1.3, made GT10 unconditional:
  confirmed.

## GTZerr: erratum to GTZ12

- B. Green, T. Tao and T. Ziegler, *Erratum for "An inverse theorem for the Gowers U^{s+1}[N]-norm"*,
  6 pp., April 2024 (the date is given by the arXiv abstract; the PDF carries none). No DOI, no
  Crossref record, no journal version.
- Cited as the ancillary file of arXiv:1009.3998v4: `https://arxiv.org/src/1009.3998v4/anc/erratum.pdf`,
  SHA-256 `13eaa0279c49fca21baf6f3815ec9bb0a988b15f824e5a0fe6c34520b463b650`. The same text is at
  `https://terrytao.wordpress.com/wp-content/uploads/2024/04/erratum-4.pdf` (SHA-256
  `20854b64a0ff60b8df6bea9a22afb2c26306aff51c827067e2db25930a11af41`, the address given in version 1)
  and on Green's home page (`GI(s)-erratum.pdf`, SHA-256
  `9d66017c15fc99bbae83726ef27bcc16d73128c13166916f00714c84c8523383`).
- §5: cited for the corrections to GTZ12: confirmed. Title and identifier corrected (C4).

## TT25: T. Tao and J. Teräväinen, *Quantitative bounds for Gowers uniformity of the Möbius and von Mangoldt functions*

- J. Eur. Math. Soc. **27** (2025), no. 4, 1321–1384, doi:10.4171/jems/1404; arXiv:2107.02158v4.
- Retrieved: `https://arxiv.org/pdf/2107.02158v4`, SHA-256
  `dc916d4f5e6488f8fc57900db468e7e4ae6cc8317cd1ce55207d8c90563f2bbc`; the published article,
  `https://ems.press/content/serial-article-files/50199`, SHA-256
  `aa61ab7b475d70ad69aa530a2827440a239fc444854ca493bfc77b05aee4c060`.

| manuscript | in the source | status |
|---|---|---|
| §5, proof of Theorem 5.1(b): Theorem 1.6 applies (fixed, pairwise linearly independent coefficient vectors, zero constant terms, a convex body in [−N, N]^d), with error O(N^d (log log N)^{−c}) and archimedean factor vol(K_N) | Theorem 1.6, arXiv v4 p. 5 and J. Eur. Math. Soc. p. 1325 (same number): affine-linear forms with bounded coefficients, no two linear parts dependent, Ω ⊂ [−N, N]^d convex; the archimedean factor is the volume of the part of Ω where all forms are positive, which differs from K_N only on the zero sets of the forms | confirmed |
