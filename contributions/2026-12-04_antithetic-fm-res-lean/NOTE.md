# Antithetic Flow-Matching Residuals for Multi-Class Anomaly Detection: Constructive Lean 4 Universal antithetic cancellation proving any symmetric residual pair `(m + z)` and `(m - z)` cancels first-order noise exactly to twice the mean signal (`(m + z) + (m - z) = 2 * m`)

- **Original Paper:** Shayan Shashaani, Marco Tasca, Jawad Tayyub, [arXiv:2612.01546](https://arxiv.org/abs/2612.01546)
- **Date (UTC):** 2026-12-04T09:45:06Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`90c1f5bf377fb3e2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_antithetic_fm_res.py`](src/verify_antithetic_fm_res.py), [`lean/AntitheticFmRes.lean`](lean/AntitheticFmRes.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shayan Shashaani, Marco Tasca, Jawad Tayyub ([arXiv:2612.01546](https://arxiv.org/abs/2612.01546), *Antithetic Flow-Matching Residuals for Multi-Class Anomaly Detection*) study Antithetic Flow-Matching Residuals for Multi-Class Anomaly Detection.

## Our Verified Contribution

1. **Universal antithetic cancellation proving any symmetric residual pair `(m + z)` and `(m - z)` cancels first-order noise exactly to twice the mean signal (`(m + z) + (m - z) = 2 * m`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Antithetic Flow-Matching Paired-Residual Mean Cancellation) (Python `0/0/0`, `90c1f5bf377fb3e2`):** exact-Q/integer verification.
