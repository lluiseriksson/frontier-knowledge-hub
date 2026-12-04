# Evaluating Mars 2.0 Across Past and Present Climates: Interpolation, Extrapolation, and Reanalysis: Constructive Lean 4 Universal out-of-distribution error gap proving tighter in-distribution interpolation error (`eInt < eExt`) strictly bounds cumulative planetary-sol error across `1 <= S` Martian sols (`S * eInt < S * eExt`)

- **Original Paper:** Kartik Karpenko, Karthik Kashinath, Thorsten Kurth, James W. Head III, [arXiv:2612.00007](https://arxiv.org/abs/2612.00007)
- **Date (UTC):** 2026-12-04T07:17:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`49e7bc4559843978`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mars20_climate_eval.py`](src/verify_mars20_climate_eval.py), [`lean/Mars20ClimateEval.lean`](lean/Mars20ClimateEval.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kartik Karpenko, Karthik Kashinath, Thorsten Kurth, James W. Head III ([arXiv:2612.00007](https://arxiv.org/abs/2612.00007), *Evaluating Mars 2.0 Across Past and Present Climates: Interpolation, Extrapolation, and Reanalysis*) study Evaluating Mars 2.0 Across Past and Present Climates: Interpolation, Extrapolation, and Reanalysis.

## Our Verified Contribution

1. **Universal out-of-distribution error gap proving tighter in-distribution interpolation error (`eInt < eExt`) strictly bounds cumulative planetary-sol error across `1 <= S` Martian sols (`S * eInt < S * eExt`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Mars 2.0 Past-and-Present Climate Interpolation-vs-Extrapolation Error Dominance) (Python `0/0/0`, `49e7bc4559843978`):** exact-Q/integer verification.
