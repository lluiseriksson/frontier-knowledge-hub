# Sweep #24182 — Liouville theorems and solvability for Biharmonic Choquard equations with Navier boundary conditions (`arXiv:2612.10321`, Cycle #2616)

- **Date:** 2026-12-09
- **Paper:** *Liouville theorems and solvability for Biharmonic Choquard equations with Navier boundary conditions*, `arXiv:2612.10321` (`Analysis of PDEs, Biharmonic Choquard Equations (math.AP)`)
- **Contribution:** [#21851 — `contributions/2026-12-09_biharmonic_choquard_navier/NOTE.md`](../contributions/2026-12-09_biharmonic_choquard_navier/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24087` | **Verifier SHA-256:** `a9384395daafc9e3cdc18e169eae16790119da0a09476217475664bddee55690`
- **Verification:** **CLEAN PASS** — `python -W error verify_biharmonic_choquard_navier.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BiharmonicChoquardNavier.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Riesz weight equivalence, critical exponent scaling gaps (N=5,6,8), and Navier boundary quadratic checks
- Formalized 20 Init-only Lean 4.36.0 theorems including triangle_weight_bound, hls_critical_num_gt_den, and navier_quadratic_poly_symm (ALL_ZERO_BAD)
