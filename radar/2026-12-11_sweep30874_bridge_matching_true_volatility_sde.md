# Sweep #30874 — Which SDE Does Bridge Matching Learn from Time Series? (`arXiv:2612.17252`, Cycle #3523)

- **Date:** 2026-12-11
- **Paper:** *Which SDE Does Bridge Matching Learn from Time Series?*, `arXiv:2612.17252` (`Machine Learning (stat.ML); Machine Learning (cs.LG)`)
- **Contribution:** [#27638 — `contributions/2026-12-11_bridge_matching_true_volatility_sde/NOTE.md`](../contributions/2026-12-11_bridge_matching_true_volatility_sde/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30334` | **Verifier SHA-256:** `60cd4311365866ff0c253ec7c11085da5978d38ad6a00945b9530c3fb610b516`
- **Verification:** **CLEAN PASS** — `python -W error verify_bridge_matching_true_volatility_sde.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BridgeMatchingTrueVolatilitySde.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q stochastic-SDE suites confirming eq:K_minus_Gamma, harmonic rho=0 law, eq:B_identity, and exact drift-free 3-point residual r_k
- Formalized 20 Init-only Lean 4.36.0 theorems including drift_cancels_in_three_point_bridge, k_minus_gamma_vs_k_minus_sigma, and b_identity_cleared (ALL_ZERO_BAD)
