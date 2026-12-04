# AD-EnKF with Adaptive Inflation for Data-Driven State Estimation: Constructive Lean 4 Universal ensemble-inflation monotonicity proving any inflation factor `1 <= lam` prevents covariance shrinkage (`P <= lam * P`), and strictly inflates positive covariance `1 <= P` whenever `2 <= lam`

- **Original Paper:** Jordan Ramassamy, Sixin Zhang, Selime Gürol, Serge Gratton, [arXiv:2612.01935](https://arxiv.org/abs/2612.01935)
- **Date (UTC):** 2026-12-04T07:16:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`28707ace17886a1e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_adenkf_inflat.py`](src/verify_adenkf_inflat.py), [`lean/AdenkfInflat.lean`](lean/AdenkfInflat.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jordan Ramassamy, Sixin Zhang, Selime Gürol, Serge Gratton ([arXiv:2612.01935](https://arxiv.org/abs/2612.01935), *AD-EnKF with Adaptive Inflation for Data-Driven State Estimation*) study AD-EnKF with Adaptive Inflation for Data-Driven State Estimation.

## Our Verified Contribution

1. **Universal ensemble-inflation monotonicity proving any inflation factor `1 <= lam` prevents covariance shrinkage (`P <= lam * P`), and strictly inflates positive covariance `1 <= P` whenever `2 <= lam` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AD-EnKF Adaptive Covariance-Inflation Anti-Collapse Lower Bound) (Python `0/0/0`, `28707ace17886a1e`):** exact-Q/integer verification.
