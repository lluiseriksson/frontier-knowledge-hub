# Quantile Regression by Composition: Constructive Lean 4 Universal Non-Crossing Quantile Spread proving ordered conditional quantiles `qLo < qMed < qHi` satisfy strict interquartile span `qLo < qHi` equal to exact sum of lower and upper half-spreads `(qMed - qLo) + (qHi - qMed) = qHi - qLo`.

- **Original Paper:** Rong Jiang, Jiangfeng Wang, Keming Yu, [arXiv:2612.04914](https://arxiv.org/abs/2612.04914)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9af014bf3a9e3e2b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_comp_quant_reg.py`](src/verify_comp_quant_reg.py), [`lean/CompQuantReg.lean`](lean/CompQuantReg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rong Jiang, Jiangfeng Wang, Keming Yu ([arXiv:2612.04914](https://arxiv.org/abs/2612.04914), *Quantile Regression by Composition*) study Quantile Regression by Composition.

## Our Verified Contribution

1. **Universal Non-Crossing Quantile Spread proving ordered conditional quantiles `qLo < qMed < qHi` satisfy strict interquartile span `qLo < qHi` equal to exact sum of lower and upper half-spreads `(qMed - qLo) + (qHi - qMed) = qHi - qLo`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Compositional Non-Crossing Quantile-Curve Monotonicity Identity) (Python `0/0/0`, `9af014bf3a9e3e2b`):** exact-Q/integer verification.
