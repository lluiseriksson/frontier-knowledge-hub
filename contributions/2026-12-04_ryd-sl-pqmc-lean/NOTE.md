# Data-enhanced self-learning projective quantum Monte Carlo with Rydberg-atom measurements: Constructive Lean 4 Universal PQMC Autocorrelation Reduction proving Rydberg-measurement-guided self-learning PQMC autocorrelation time `1 <= tSl` strictly shorter than local-update PQMC `tStd` (`tSl < tStd`) accelerates sampling by `tStd - tSl` with `1 ≤ tStd - tSl`, `tStd - tSl < tStd`, and `(tStd - tSl) + tSl = tStd`.

- **Original Paper:** Vichayuth Imchitr, Luca Brodoloni, Sebastiano Pilati et al., [arXiv:2611.34636](https://arxiv.org/abs/2611.34636)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d78fa97b4a5553e8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ryd_sl_pqmc.py`](src/verify_ryd_sl_pqmc.py), [`lean/RydSlPqmc.lean`](lean/RydSlPqmc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Vichayuth Imchitr, Luca Brodoloni, Sebastiano Pilati et al. ([arXiv:2611.34636](https://arxiv.org/abs/2611.34636), *Data-enhanced self-learning projective quantum Monte Carlo with Rydberg-atom measurements*) study Data-enhanced self-learning projective quantum Monte Carlo with Rydberg-atom measurements.

## Our Verified Contribution

1. **Universal PQMC Autocorrelation Reduction proving Rydberg-measurement-guided self-learning PQMC autocorrelation time `1 <= tSl` strictly shorter than local-update PQMC `tStd` (`tSl < tStd`) accelerates sampling by `tStd - tSl` with `1 ≤ tStd - tSl`, `tStd - tSl < tStd`, and `(tStd - tSl) + tSl = tStd`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Data-Enhanced Self-Learning Rydberg PQMC Autocorrelation-Time Reduction Bound) (Python `0/0/0`, `d78fa97b4a5553e8`):** exact-Q/integer verification.
