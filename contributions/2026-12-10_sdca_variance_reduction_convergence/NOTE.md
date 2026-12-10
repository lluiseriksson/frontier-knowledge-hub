# Variance Reduction Note 8: The Convergence of SDCA (`arXiv:2612.09836`)

- **Cycle:** `#2818` | **Contrib:** `#23208` | **Sweep:** `#25719`
- **Opportunity ID:** `OPP-2026-12-10-25624`
- **Domain:** `Convex Optimization & Dual Coordinate Methods, SDCA Convergence (math.OC)`
- **Python Verifier (`-W error`):** [`verify_sdca_convergence.py`](./verify_sdca_convergence.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=07efb40ded6ced6703adaf103c7d51653bbe59051c89054cd593ff4df0bb6851`
- **Lean 4.36.0 Module:** [`lean/SDCAConvergence.lean`](./lean/SDCAConvergence.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact ridge Fenchel gap G_0=285049/819200 & expected gain >= G_0/M (M=29/4), linear rate (1-1/M)^T (6561/4000, tail 27/4), and KKT coordinate match -a1 = -1063/1700.

- Verified 3 exact-Q suites covering Fenchel-Young ridge duality gap and exact coordinate gain, geometric contraction & tail averaging, and KKT gradient match
- Formalized 20 Init-only Lean 4.36.0 theorems including fenchel_ridge_gap_identity, dual_step_quad_optimality, and kkt_residual_zero (ALL_ZERO_BAD)
