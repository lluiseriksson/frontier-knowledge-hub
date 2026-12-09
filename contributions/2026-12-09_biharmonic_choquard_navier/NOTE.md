# Liouville theorems and solvability for Biharmonic Choquard equations with Navier boundary conditions (`arXiv:2612.10321`)

- **Cycle:** `#2616` | **Contrib:** `#21851` | **Sweep:** `#24182`
- **Opportunity ID:** `OPP-2026-12-09-24087`
- **Domain:** `Analysis of PDEs, Biharmonic Choquard Equations (math.AP)`
- **Python Verifier (`-W error`):** [`verify_biharmonic_choquard_navier.py`](./verify_biharmonic_choquard_navier.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a9384395daafc9e3cdc18e169eae16790119da0a09476217475664bddee55690`
- **Lean 4.36.0 Module:** [`lean/BiharmonicChoquardNavier.lean`](./lean/BiharmonicChoquardNavier.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies weighted half-space integrability equivalence (1+|y|)<=C(1+|x0-y|), HLS critical Pohozaev exponents (N+alpha)/(N-4), and Navier Dirichlet split.

- Verified 3 exact-Q Riesz weight equivalence, critical exponent scaling gaps (N=5,6,8), and Navier boundary quadratic checks
- Formalized 20 Init-only Lean 4.36.0 theorems including triangle_weight_bound, hls_critical_num_gt_den, and navier_quadratic_poly_symm (ALL_ZERO_BAD)
