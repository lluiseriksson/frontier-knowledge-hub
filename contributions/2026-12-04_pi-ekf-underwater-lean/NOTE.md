# A Physics-Informed EKF with Cross-Covariance Awareness for Underwater Navigation: Constructive Lean 4 Universal 2x2 PSD-covariance margin proving whenever diagonal state variances `p11, p22` satisfy `c * c < p11 * p22` for cross-covariance `c`, the determinant slack `p11 * p22 - c * c` is strictly positive (`1 <= p11 * p22 - c * c`)

- **Original Paper:** Arup Kumar Sahoo, Itzik Klein, [arXiv:2612.01340](https://arxiv.org/abs/2612.01340)
- **Date (UTC):** 2026-12-04T09:45:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2fd54653b382401f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pi_ekf_underwater.py`](src/verify_pi_ekf_underwater.py), [`lean/PiEkfUnderwater.lean`](lean/PiEkfUnderwater.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Arup Kumar Sahoo, Itzik Klein ([arXiv:2612.01340](https://arxiv.org/abs/2612.01340), *A Physics-Informed EKF with Cross-Covariance Awareness for Underwater Navigation*) study A Physics-Informed EKF with Cross-Covariance Awareness for Underwater Navigation.

## Our Verified Contribution

1. **Universal 2x2 PSD-covariance margin proving whenever diagonal state variances `p11, p22` satisfy `c * c < p11 * p22` for cross-covariance `c`, the determinant slack `p11 * p22 - c * c` is strictly positive (`1 <= p11 * p22 - c * c`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Underwater Physics-Informed EKF Cross-Covariance Determinant Margin) (Python `0/0/0`, `2fd54653b382401f`):** exact-Q/integer verification.
