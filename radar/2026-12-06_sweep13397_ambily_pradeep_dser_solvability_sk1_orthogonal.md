# Sweep #13397 — Ambily-Pradeep (arXiv:2504.16509): Solvability & Nilpotency of SK_1 Orthogonal DSER Groups (`arXiv:2504.16509`, Cycle #1175)

- **Date:** 2026-12-06
- **Paper:** *Solvability of the SK_1-analog of the orthogonal groups*, `arXiv:2504.16509` (`math.KT`)
- **Contribution:** [#12509 — `contributions/2026-12-06_ambily_pradeep_dser_solvability_sk1_orthogonal/NOTE.md`](../contributions/2026-12-06_ambily_pradeep_dser_solvability_sk1_orthogonal/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13427` | **Lemma ID:** `LEM-2026-12-06-333316534`
- **Verification:** **CLEAN PASS** — verify_ambily_pradeep_dser_solvability_sk1_orthogonal.py PASS 64/64 + AmbilyPradeepDSEROrthogonal.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `bc6379f605314254ca6ace1ea85c772555515d673ecf34ff6869b3d87a4ecb8f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact Eichler transvections T_{u,v} over Fraction preserve phi, have det=1, obey v-additivity T_{u,v1} T_{u,v2} = T_{u,v1+v2}, and conjugate equivariantly under O(M) reflections.
Confirmed explicitly in SO(R[t]/(t^3)) that single commutators collapse to order-t^2 Lie commutators and all double commutators [[g,h],k] and [[g,h],[h,k]] vanish identically.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems covering hyperbolic polarization, Eichler form preservation/additivity, DSER rank bounds, and mod-t^3 associativity.
