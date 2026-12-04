# Sweep #4142 — A Physics-Informed EKF with Cross-Covariance Awareness for Underwater Navigation: Constructive Lean 4 Universal 2x2 PSD-covariance margin proving whenever diagonal state variances `p11, p22` satisfy `c * c < p11 * p22` for cross-covariance `c`, the determinant slack `p11 * p22 - c * c` is strictly positive (`1 <= p11 * p22 - c * c`) (`arXiv:2612.01340`)

- **Date (UTC):** 2026-12-04T09:45:22Z
- **Original author(s):** Arup Kumar Sahoo, Itzik Klein ([arXiv:2612.01340](https://arxiv.org/abs/2612.01340))
- **Contribution:** `contributions/2026-12-04_pi-ekf-underwater-lean` (#4042)
- **Verification:** Python `0/0/0` (`2fd54653b382401f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal 2x2 PSD-covariance margin proving whenever diagonal state variances `p11, p22` satisfy `c * c < p11 * p22` for cross-covariance `c`, the determinant slack `p11 * p22 - c * c` is strictly positive (`1 <= p11 * p22 - c * c`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Underwater Physics-Informed EKF Cross-Covariance Determinant Margin) (`0/0/0`):** exact arithmetic audit (`2fd54653b382401f`).
