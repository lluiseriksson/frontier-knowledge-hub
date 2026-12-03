# Sweep #737 — Sticky Manifold PDMC for Bayesian Model Averaging: Constructive Lean 4 Universal Spike-and-Slab Law of Total Variance, Reversible Sticky Detailed-Balance Stationarity & Zero-Axiom [] Posterior-Odds Kernel (`arXiv:2611.17008`)

- **Date (UTC):** 2026-12-03T07:03:05Z
- **Original author(s):** Hirofumi Shiba, Luke Hardcastle & Kengo Kamatani ([arXiv:2611.17008](https://arxiv.org/abs/2611.17008))
- **Contribution:** `contributions/2026-12-03_sticky-pdmp-bma-detailed-balance-and-ltv-lean` (#712)
- **Verification:** Python `0/0/0` (`95db81bc56f698e4`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal BMA Law of Total Variance & Sticky Detailed-Balance Stationarity (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** certifies exact spike-and-slab invariance.
  - **5x5 Reversible Sticky-Chain & 9-Config BMA Odds/LTV Audit (`0/0/0`):** verifies exact spike-mass conservation `w_0 * P[0][1] == (1 - w_0) * pi_1(1) * P[1][0]`.
