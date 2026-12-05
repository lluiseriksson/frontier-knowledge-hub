# Post-processing probabilities of exceeding historical heat records: Constructive Lean 4 Universal Exceedance-Probability Conservation proving calibrated exceedance mass `pExc` and non-exceedance mass `1 <= pNo` summing to `pExc + pNo = denom` satisfy `pExc < denom` and `denom - pExc = pNo`.

- **Original Paper:** Yucan Wang, Li Zhang, Yang Hou, [arXiv:2611.40734](https://arxiv.org/abs/2611.40734)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d87af755a218d40b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_heat_rec_prob.py`](src/verify_heat_rec_prob.py), [`lean/HeatRecProb.lean`](lean/HeatRecProb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yucan Wang, Li Zhang, Yang Hou ([arXiv:2611.40734](https://arxiv.org/abs/2611.40734), *Post-processing probabilities of exceeding historical heat records*) study Post-processing probabilities of exceeding historical heat records.

## Our Verified Contribution

1. **Universal Exceedance-Probability Conservation proving calibrated exceedance mass `pExc` and non-exceedance mass `1 <= pNo` summing to `pExc + pNo = denom` satisfy `pExc < denom` and `denom - pExc = pNo`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Historical Heat-Record Exceedance Probability Complementarity Identity) (Python `0/0/0`, `d87af755a218d40b`):** exact-Q/integer verification.
