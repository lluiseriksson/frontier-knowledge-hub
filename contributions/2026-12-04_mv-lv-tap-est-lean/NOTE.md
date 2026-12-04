# Scalable Transformer Tap Estimation for Realistic MV/LV Distribution Networks: Constructive Lean 4 Universal OLTC Tap-Step Linearity & Strict Monotonicity proving for positive voltage step `1 <= dv` and tap indices `k1 < k2` in `Int`, regulated voltage satisfies `(vNom + k2 * dv) - (vNom + k1 * dv) = (k2 - k1) * dv` and `vNom + k1 * dv < vNom + k2 * dv`

- **Original Paper:** Senne Stieners, Mohamed Numair, Marta Vanin, [arXiv:2612.06052](https://arxiv.org/abs/2612.06052)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9e0e81b709e6564a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mv_lv_tap_est.py`](src/verify_mv_lv_tap_est.py), [`lean/MvLvTapEst.lean`](lean/MvLvTapEst.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Senne Stieners, Mohamed Numair, Marta Vanin ([arXiv:2612.06052](https://arxiv.org/abs/2612.06052), *Scalable Transformer Tap Estimation for Realistic MV/LV Distribution Networks*) study Scalable Transformer Tap Estimation for Realistic MV/LV Distribution Networks.

## Our Verified Contribution

1. **Universal OLTC Tap-Step Linearity & Strict Monotonicity proving for positive voltage step `1 <= dv` and tap indices `k1 < k2` in `Int`, regulated voltage satisfies `(vNom + k2 * dv) - (vNom + k1 * dv) = (k2 - k1) * dv` and `vNom + k1 * dv < vNom + k2 * dv` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MV/LV Distribution Transformer Discrete Tap-Voltage Monotonicity) (Python `0/0/0`, `9e0e81b709e6564a`):** exact-Q/integer verification.
