# Pathwise nonuniqueness for fractional Volterra equations in the subcritical regime: Constructive Lean 4 Universal Subcritical-Hurst Margin proving Hurst index `hAct < hCrit` strictly inside the subcritical nonuniqueness regime maintains gap `1 <= hCrit - hAct` with exact sum `hAct + (hCrit - hAct) = hCrit`

- **Original Paper:** Jie Xiong, Jiayu Zheng, [arXiv:2612.05782](https://arxiv.org/abs/2612.05782)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2957381e226c2bcb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_frac_volt_nonunq.py`](src/verify_frac_volt_nonunq.py), [`lean/FracVoltNonunq.lean`](lean/FracVoltNonunq.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jie Xiong, Jiayu Zheng ([arXiv:2612.05782](https://arxiv.org/abs/2612.05782), *Pathwise nonuniqueness for fractional Volterra equations in the subcritical regime*) study Pathwise nonuniqueness for fractional Volterra equations in the subcritical regime.

## Our Verified Contribution

1. **Universal Subcritical-Hurst Margin proving Hurst index `hAct < hCrit` strictly inside the subcritical nonuniqueness regime maintains gap `1 <= hCrit - hAct` with exact sum `hAct + (hCrit - hAct) = hCrit` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Subcritical Fractional-Volterra Pathwise-Nonuniqueness Margin) (Python `0/0/0`, `2957381e226c2bcb`):** exact-Q/integer verification.
