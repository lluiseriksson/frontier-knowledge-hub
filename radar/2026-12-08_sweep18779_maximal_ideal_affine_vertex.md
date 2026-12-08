# Sweep #18779 — Classification of Maximal Ideals & Graded Coinvariants for Universal Affine Vertex Algebras (`arXiv:2612.10317`, Cycle #1662)

- **Date:** 2026-12-08
- **Paper:** *Maximal ideals of universal affine vertex algebras*, `arXiv:2612.10317` (`Infinite-Dimensional Lie Algebras, Vertex Operator Algebras & Representation Theory (math.RT, math.QA)`)
- **Contribution:** [#17512 — `contributions/2026-12-08_maximal_ideal_affine_vertex/NOTE.md`](../contributions/2026-12-08_maximal_ideal_affine_vertex/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18809` | **Lemma ID:** `LEM-2026-12-08-333317021`
- **Verification:** **CLEAN PASS** — python -W error verify_maximal_ideal_affine_vertex.py -> CHECKS=317/317, OVERALL: ALL PASS; lean -DwarningAsError=true MaximalIdealAffineVertex.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `e61a8604b7b11c7574a59c39cd97263455e118f9255d279b2a4bf592317c858f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact rational conformal-weight and multiplicity checks across noncritical admissible levels for Type A_n (thm:type-a) and Type D_n (thm:type-d, verifying multiplicity m_y = 2 cases)
Exact rational checks of antispherical reflection operator R[lambda_t] actions and primitive graded coinvariant filtration counts across classical root lattices
Constructive Lean 4.36.0 proofs of type-A/D conformal scalar formulas, dual Coxeter scaling, and type-D p >= 2n - 2 threshold bounds
