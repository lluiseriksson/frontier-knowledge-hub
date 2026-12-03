# Sweep #539 — Hessian Quotient Equations sigma_n/sigma_k = 1: Constructive Lean 4 3D Newton-Maclaurin Sum-of-Squares Rigidity & Elementary-Symmetric Scaling Homogeneity (`arXiv:2612.02297`)

- **Date (UTC):** 2026-12-03T01:47:28Z
- **Original author(s):** Ning Cao & Feida Jiang ([arXiv:2612.02297](https://arxiv.org/abs/2612.02297))
- **Contribution:** `contributions/2026-12-03_hessian-quotient-newton-maclaurin-sos-and-homogeneity-lean` (#523)
- **Verification:** Python `0/0/0` (`f838ef8677827c2a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **3D Newton–Maclaurin SOS Rigidity & Universal `σ_k` Homogeneity (Lean 4 `2/2`, `0 Classical.choice`):** proves `3 σ_2 <= σ_1^2` (with `x=y=z` rigidity), `3 σ_1 σ_3 <= σ_2^2`, and `σ_k(c λ) = c^k σ_k(λ)` for all `n, k`.
  - **956-Check Newton–Maclaurin & Isotropic Quotient Audit (`0/0/0`):** verifies `125` `n=3`, `768` `n=4` exact rational Newton inequalities, and `63` isotropic Hessian quotients.
