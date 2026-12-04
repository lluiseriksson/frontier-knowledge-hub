# Bivariate Skew-Normal Random-effects Model for Individual Participant Data Meta-analysis of Diagnostic Test Accuracy Studies: Constructive Lean 4 Universal equivalence proving Youden J > 0 (`Se + Sp > 1`, cleared denominators) holds IFF `tp * tn > fp * fn` (`DOR > 1`)

- **Original Paper:** Diribsa T. Bedada, Zelalem F. Negeri, [arXiv:2612.00504](https://arxiv.org/abs/2612.00504)
- **Date (UTC):** 2026-12-04T02:34:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b38757e5cce7f546`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dta_youden_dor.py`](src/verify_dta_youden_dor.py), [`lean/DtaYoudenDor.lean`](lean/DtaYoudenDor.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Diribsa T. Bedada, Zelalem F. Negeri ([arXiv:2612.00504](https://arxiv.org/abs/2612.00504), *Bivariate Skew-Normal Random-effects Model for Individual Participant Data Meta-analysis of Diagnostic Test Accuracy Studies*) study Bivariate Skew-Normal Random-effects Model for Individual Participant Data Meta-analysis of Diagnostic Test Accuracy Studies.

## Our Verified Contribution

1. **Universal equivalence proving Youden J > 0 (`Se + Sp > 1`, cleared denominators) holds IFF `tp * tn > fp * fn` (`DOR > 1`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Diagnostic Test Accuracy Youden J and Positive DOR Equivalence) (Python `0/0/0`, `b38757e5cce7f546`):** exact-Q/integer verification.
