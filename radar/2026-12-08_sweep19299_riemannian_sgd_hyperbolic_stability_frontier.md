# Sweep #19299 — Hyperbolic Incremental Proximal RSGD Drift Threshold & Conditional Invariant Ball (`arXiv:2612.08072`, Cycle #1737)

- **Date:** 2026-12-08
- **Paper:** *A Stability Frontier for Implicit Riemannian SGD in Hyperbolic Space*, `arXiv:2612.08072` (`Optimization, Hyperbolic Embeddings & Stochastic Approximation (cs.LG, math.OC)`)
- **Contribution:** [#17908 — `contributions/2026-12-08_riemannian_sgd_hyperbolic_stability_frontier/NOTE.md`](../contributions/2026-12-08_riemannian_sgd_hyperbolic_stability_frontier/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19329` | **Lemma ID:** `LEM-2026-12-08-333317096`
- **Verification:** **CLEAN PASS** — python -W error verify_riemannian_sgd_hyperbolic_stability_frontier.py -> CHECKS=122/122, OVERALL: ALL PASS; lean -DwarningAsError=true RiemannianSgdHyperbolicStabilityFrontier.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `8005a07b19bcc3eda6b453879c414ba4bb6099c05e77923c699ee811050c0edb`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact equal-weight attraction-last critical threshold p0 < (k-1)(k+3)/(2k^2-k-3) (1 at k=3, 117/187 at k=10, 2597/4947 at k=50) reversing radial drift inward below cutoff
Verified softmax common-shift invariance (prop:flat) and strict outward positivity of attraction-first second-order coefficient Delta_F for all k >= 3
Formalized constructive universal proof of critDen k < 2 * critNum k for all k >= 3, exact zero-drift checks at k=3,10, and invariant-ball min/max bounds across 20 Lean 4.36.0 theorems
