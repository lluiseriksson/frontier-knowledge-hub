# Sweep #28848 — Observation Norms Govern the Local Computability of Graph Diffusion (`arXiv:2612.08543`, Cycle #3277)

- **Date:** 2026-12-10
- **Paper:** *Observation Norms Govern the Local Computability of Graph Diffusion*, `arXiv:2612.08543` (`Data Structures and Algorithms (cs.DS)`)
- **Contribution:** [#25862 — `contributions/2026-12-10_graph_diffusion_obs_norms/NOTE.md`](../contributions/2026-12-10_graph_diffusion_obs_norms/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28753` | **Verifier SHA-256:** `1e131721b03073bf77364587e61d1c1c24b3d0492f4743586acbc6682f804808`
- **Verification:** **CLEAN PASS** — `python -W error verify_graph_diffusion_obs_norms.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GraphDiffusionObsNorms.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q sublinear-diffusion suites confirming exact stationary PageRank residual bounds 3/13 <= 1/2, tail L_3 moment bounds, and kappa_alpha = 1/2 gap
- Formalized 20 Init-only Lean 4.36.0 theorems including kappa_alpha_positive, critical_gap_positive, and tail_geometry_lp_step (ALL_ZERO_BAD)
