# An Equilibrium Analysis on China's Higher Education Market under Admission Uncertainty: Constructive Lean 4 Universal admission-clearing identity proving feasible enrollment (`filled <= quota`) partitions total institutional quota exactly into matriculated and unfilled seats (`filled + (quota - filled) = quota`)

- **Original Paper:** Lei Qin, Xiwen Tang, [arXiv:2612.01013](https://arxiv.org/abs/2612.01013)
- **Date (UTC):** 2026-12-04T07:17:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b47c683fc479feec`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_higher_ed_admit_eq.py`](src/verify_higher_ed_admit_eq.py), [`lean/HigherEdAdmitEq.lean`](lean/HigherEdAdmitEq.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lei Qin, Xiwen Tang ([arXiv:2612.01013](https://arxiv.org/abs/2612.01013), *An Equilibrium Analysis on China's Higher Education Market under Admission Uncertainty*) study An Equilibrium Analysis on China's Higher Education Market under Admission Uncertainty.

## Our Verified Contribution

1. **Universal admission-clearing identity proving feasible enrollment (`filled <= quota`) partitions total institutional quota exactly into matriculated and unfilled seats (`filled + (quota - filled) = quota`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Higher-Education Admission-Market Seat-Clearing Conservation Law) (Python `0/0/0`, `b47c683fc479feec`):** exact-Q/integer verification.
