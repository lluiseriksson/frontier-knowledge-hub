# A Bayesian Learning-to-Rank Pipeline for Narrative-Based Data Envelopment Analysis: Constructive Lean 4 Universal DEA Frontier-Efficiency Characterization proving any DMU bounded by the efficient frontier `yObs <= yFront` achieves full Pareto efficiency (`yObs = yFront`) if and only if inefficiency slack vanishes (`yFront - yObs = 0`)

- **Original Paper:** Hashem Omrani, Raha Imanirad, Wade Cook, Adam Diamant, [arXiv:2612.04450](https://arxiv.org/abs/2612.04450)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4df763c27476012f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bayes_dea_ltr.py`](src/verify_bayes_dea_ltr.py), [`lean/BayesDeaLtr.lean`](lean/BayesDeaLtr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hashem Omrani, Raha Imanirad, Wade Cook, Adam Diamant ([arXiv:2612.04450](https://arxiv.org/abs/2612.04450), *A Bayesian Learning-to-Rank Pipeline for Narrative-Based Data Envelopment Analysis*) study A Bayesian Learning-to-Rank Pipeline for Narrative-Based Data Envelopment Analysis.

## Our Verified Contribution

1. **Universal DEA Frontier-Efficiency Characterization proving any DMU bounded by the efficient frontier `yObs <= yFront` achieves full Pareto efficiency (`yObs = yFront`) if and only if inefficiency slack vanishes (`yFront - yObs = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Bayesian Narrative Data-Envelopment-Analysis Frontier-Efficiency Law) (Python `0/0/0`, `4df763c27476012f`):** exact-Q/integer verification.
