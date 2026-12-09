# Sweep #22164 — The Billiard Shake-and-Bake Algorithm for Uniform Sampling on the Boundary of Convex Polytopes (`arXiv:2612.10874`, Cycle #2377)

- **Date:** 2026-12-09
- **Paper:** *The Billiard Shake-and-Bake Algorithm for Uniform Sampling on the Boundary of Convex Polytopes*, `arXiv:2612.10874` (`Convex Polytope Boundary MCMC Billiard Shake-and-Bake (stat.CO, cs.CG, math.OC, q-bio.QM)`)
- **Contribution:** [#20113 — `contributions/2026-12-09_billiard_shake_bake_kernel/NOTE.md`](../contributions/2026-12-09_billiard_shake_bake_kernel/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22194` | **Verifier SHA-256:** `e342e5d46c1152bd8097449614ddab9c7fe18a74cdb6b1937a5356f6416ac2c6`
- **Verification:** **CLEAN PASS** — `python -W error verify_billiard_shake_bake_kernel.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BilliardShakeBakeKernel.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q trajectory chord-sum positivity, reflection transition kernel density, and finite budget simplex checks
- Formalized 20 Init-only Lean 4.36.0 theorems including pathLen3_pos, kernNum_neg_left, and tvGapNonneg_symm (ALL_ZERO_BAD)
