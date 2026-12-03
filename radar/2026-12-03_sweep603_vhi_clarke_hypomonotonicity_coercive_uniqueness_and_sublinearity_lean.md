# Sweep #603 — Variational-Hemivariational Inequalities with Nonlinear History Dependence: Constructive Lean 4 Weak-Convexity Hypomonotonicity, m_A > rho Stability/Uniqueness & Clarke Sublinearity (`arXiv:2612.01753`)

- **Date (UTC):** 2026-12-03T03:40:20Z
- **Original author(s):** Pawel Szafraniec ([arXiv:2612.01753](https://arxiv.org/abs/2612.01753))
- **Contribution:** `contributions/2026-12-03_vhi-clarke-hypomonotonicity-coercive-uniqueness-and-sublinearity-lean` (#587)
- **Verification:** Python `0/0/0` (`2adc4a9bfd0a2e97`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Weak-Convexity Hypomonotonicity, `m_A > rho` VHI Uniqueness & Clarke Sublinearity (Lean 4 `3/3`, `0 Classical.choice`):** proves `-rho`-hypomonotonicity, coercive stability `(m_A - rho)(u_1-u_2)^2 <= (f_1-f_2)(u_1-u_2)`, uniqueness, and kink directional sublinearity/support duality.
  - **1,400-Check Clarke VHI Sensitivity Audit (`0/0/0`):** verifies 1,200 hypomonotonicity pairs, 150 closed-form VHI Lipschitz checks, and 50 sublinearity checks.
