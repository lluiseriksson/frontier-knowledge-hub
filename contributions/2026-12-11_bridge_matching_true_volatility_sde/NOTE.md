# Which SDE Does Bridge Matching Learn from Time Series? (`arXiv:2612.17252`)

- **Cycle:** `#3523` | **Contrib:** `#27638` | **Sweep:** `#30874`
- **Opportunity ID:** `OPP-2026-12-11-30334`
- **Domain:** `Machine Learning (stat.ML); Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_bridge_matching_true_volatility_sde.py`](./verify_bridge_matching_true_volatility_sde.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=60cd4311365866ff0c253ec7c11085da5978d38ad6a00945b9530c3fb610b516`
- **Lean 4.36.0 Module:** [`BridgeMatchingTrueVolatilitySde.lean`](./BridgeMatchingTrueVolatilitySde.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Gaussian bridge matching SDE identifiability K*_alpha = Sigma iff Gamma = Sigma (cor:identifiability, eq:K_minus_Gamma, harmonic K* at rho = 0) and proves drift-mu cancellation in 3-observation irregular-gap Brownian-bridge volatility MLE r_k / sqrt(a_k) (eq:residual).

- Verified 3 exact-Q stochastic-SDE suites confirming eq:K_minus_Gamma, harmonic rho=0 law, eq:B_identity, and exact drift-free 3-point residual r_k
- Formalized 20 Init-only Lean 4.36.0 theorems including drift_cancels_in_three_point_bridge, k_minus_gamma_vs_k_minus_sigma, and b_identity_cleared (ALL_ZERO_BAD)
