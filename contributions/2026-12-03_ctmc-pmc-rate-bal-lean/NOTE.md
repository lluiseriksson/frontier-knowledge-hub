# Visualizing Probabilistic Model Checking: An Interactive Framework for CTMCs: Constructive Lean 4 Universal CTMC generator row-sum equivalence proving total probability conservation `q11 + q12 + q13 + q14 = 0` holds IFF diagonal exit rate equals the negated sum of outgoing transition rates (`q11 = -(q12 + q13 + q14)`)

- **Original Paper:** Ishara Mawelle Kankanamge, Joshua Jeppson, Bingqing Hu, Landon Taylor, Zhen Zhang, Yihao Sun, [arXiv:2612.02476](https://arxiv.org/abs/2612.02476)
- **Date (UTC):** 2026-12-04T04:50:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fb2f7030d329f491`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ctmc_pmc_rate_bal.py`](src/verify_ctmc_pmc_rate_bal.py), [`lean/CtmcPmcRateBal.lean`](lean/CtmcPmcRateBal.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ishara Mawelle Kankanamge, Joshua Jeppson, Bingqing Hu, Landon Taylor, Zhen Zhang, Yihao Sun ([arXiv:2612.02476](https://arxiv.org/abs/2612.02476), *Visualizing Probabilistic Model Checking: An Interactive Framework for CTMCs*) study Visualizing Probabilistic Model Checking: An Interactive Framework for CTMCs.

## Our Verified Contribution

1. **Universal CTMC generator row-sum equivalence proving total probability conservation `q11 + q12 + q13 + q14 = 0` holds IFF diagonal exit rate equals the negated sum of outgoing transition rates (`q11 = -(q12 + q13 + q14)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Population CTMC Infinitesimal-Generator Zero Row-Sum Probability Conservation) (Python `0/0/0`, `fb2f7030d329f491`):** exact-Q/integer verification.
