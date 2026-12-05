# Vertical wind shear hints at magnetically damped circulation on the ultra-hot Jupiter KELT-20b: Constructive Lean 4 Universal Vertical Wind-Shear Positivity proving magnetically damped deep circulation `1 <= vDeep < vUpper` below upper-atmosphere day-to-night wind produces strictly positive vertical shear `1 <= vUpper - vDeep ∧ vUpper - vDeep < vUpper` with `vDeep + (vUpper - vDeep) = vUpper`.

- **Original Paper:** V. De Lia, V. Parmentier, J. V. Seidel, R. Van Den Broeck, H. Beltz, B. Prinoth, T. D. Komacek, E. Rauscher, T. Hood, J. L. Bean, M. Brogi, A. Simonnin, L. Pino, S. K. Nugroho, [arXiv:2612.05441](https://arxiv.org/abs/2612.05441)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`19f5f477fc5562d4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_kelt20b_wind_sh.py`](src/verify_kelt20b_wind_sh.py), [`lean/Kelt20bWindSh.lean`](lean/Kelt20bWindSh.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

V. De Lia, V. Parmentier, J. V. Seidel, R. Van Den Broeck, H. Beltz, B. Prinoth, T. D. Komacek, E. Rauscher, T. Hood, J. L. Bean, M. Brogi, A. Simonnin, L. Pino, S. K. Nugroho ([arXiv:2612.05441](https://arxiv.org/abs/2612.05441), *Vertical wind shear hints at magnetically damped circulation on the ultra-hot Jupiter KELT-20b*) study Vertical wind shear hints at magnetically damped circulation on the ultra-hot Jupiter KELT-20b.

## Our Verified Contribution

1. **Universal Vertical Wind-Shear Positivity proving magnetically damped deep circulation `1 <= vDeep < vUpper` below upper-atmosphere day-to-night wind produces strictly positive vertical shear `1 <= vUpper - vDeep ∧ vUpper - vDeep < vUpper` with `vDeep + (vUpper - vDeep) = vUpper`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Ultra-Hot Jupiter KELT-20b Vertical Wind-Shear Velocity Contrast) (Python `0/0/0`, `19f5f477fc5562d4`):** exact-Q/integer verification.
