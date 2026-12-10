# Observation Norms Govern the Local Computability of Graph Diffusion (`arXiv:2612.08543`)

- **Cycle:** `#3277` | **Contrib:** `#25862` | **Sweep:** `#28848`
- **Opportunity ID:** `OPP-2026-12-10-28753`
- **Domain:** `Data Structures and Algorithms (cs.DS)`
- **Python Verifier (`-W error`):** [`verify_graph_diffusion_obs_norms.py`](./verify_graph_diffusion_obs_norms.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1e131721b03073bf77364587e61d1c1c24b3d0492f4743586acbc6682f804808`
- **Lean 4.36.0 Module:** [`GraphDiffusionObsNorms.lean`](./GraphDiffusionObsNorms.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies PageRank fixed-point pi = [8/13, 3/13, 2/13] residual certificate ||z - pi||_1 = 3/13 <= ||r||_1/alpha = 1/2 (eq:methods-reference-certificate), L_p heavy-tail inequality <= eta^{p-1} (eq:tail-geometry), and critical cluster gap Delta = 1/10 (eq:critical-delta).

- Verified 3 exact-Q sublinear-diffusion suites confirming exact stationary PageRank residual bounds 3/13 <= 1/2, tail L_3 moment bounds, and kappa_alpha = 1/2 gap
- Formalized 20 Init-only Lean 4.36.0 theorems including kappa_alpha_positive, critical_gap_positive, and tail_geometry_lp_step (ALL_ZERO_BAD)
