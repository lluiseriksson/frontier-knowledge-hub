# The Billiard Shake-and-Bake Algorithm for Uniform Sampling on the Boundary of Convex Polytopes (`arXiv:2612.10874`)

- **Cycle:** `#2377` | **Contrib:** `#20113` | **Sweep:** `#22164`
- **Opportunity ID:** `OPP-2026-12-09-22194`
- **Domain:** `Convex Polytope Boundary MCMC Billiard Shake-and-Bake (stat.CO, cs.CG, math.OC, q-bio.QM)`
- **Python Verifier (`-W error`):** [`verify_billiard_shake_bake_kernel.py`](./verify_billiard_shake_bake_kernel.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e342e5d46c1152bd8097449614ddab9c7fe18a74cdb6b1937a5356f6416ac2c6`
- **Lean 4.36.0 Module:** [`lean/BilliardShakeBakeKernel.lean`](./lean/BilliardShakeBakeKernel.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Billiard Shake-and-Bake multi-bounce chord sum L(v) > 0, cosine-law reflection kernel nonnegativity, and reflection-budget simplex.

- Verified 3 exact-Q trajectory chord-sum positivity, reflection transition kernel density, and finite budget simplex checks
- Formalized 20 Init-only Lean 4.36.0 theorems including pathLen3_pos, kernNum_neg_left, and tvGapNonneg_symm (ALL_ZERO_BAD)
