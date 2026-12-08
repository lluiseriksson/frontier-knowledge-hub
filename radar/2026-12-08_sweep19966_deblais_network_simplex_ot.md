# Sweep #19966 — deblais: A Network Simplex for Exact Optimal Transport in Linear Memory (`arXiv:2612.10976`, Cycle #1959)

- **Date:** 2026-12-08
- **Paper:** *deblais: A Network Simplex for Exact Optimal Transport in Linear Memory*, `arXiv:2612.10976` (`Optimization and Control (math.OC)`)
- **Contribution:** [#18470 — `contributions/2026-12-08_deblais_network_simplex_ot/NOTE.md`](../contributions/2026-12-08_deblais_network_simplex_ot/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19996` | **Verifier SHA-256:** `5d84ef29c7f8813a83beba98cd366dc4538f2c81dfb93bb23c254096b4d11d7d`
- **Verification:** **CLEAN PASS** — `python -W error verify_deblais_network_simplex_ot.py` -> `CHECKS=65`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DeblaisNetworkSimplexOt.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 65 exact-Q network-simplex primal-dual solutions, complementary slackness, centering identity c = c' + s_i + t_j, and box reduced-cost bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including dual_potential_shift_preserves_rc, centering_sq_expansion, and box_pruning_monotone (ALL_ZERO_BAD)
