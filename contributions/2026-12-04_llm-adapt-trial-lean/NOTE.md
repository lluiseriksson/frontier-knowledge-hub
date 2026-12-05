# Language Model Enhanced Adaptive Designs for Power and Participant Welfare: Constructive Lean 4 Universal Participant-Welfare Allocation Surplus proving adaptive randomization assigning `nInf < nBest` participants to the superior treatment arm inside `nBest + nInf = nTot` achieves strictly positive welfare majority `1 <= nBest - nInf` and exact cohort conservation `nBest + (nTot - nBest) = nTot`.

- **Original Paper:** Yanping Li, Waverly Wei, Xinrui Ruan, Xinwei Ma, Xiudi Li, Jingshen Wang, [arXiv:2612.04836](https://arxiv.org/abs/2612.04836)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`673d775d211a62ae`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_llm_adapt_trial.py`](src/verify_llm_adapt_trial.py), [`lean/LlmAdaptTrial.lean`](lean/LlmAdaptTrial.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yanping Li, Waverly Wei, Xinrui Ruan, Xinwei Ma, Xiudi Li, Jingshen Wang ([arXiv:2612.04836](https://arxiv.org/abs/2612.04836), *Language Model Enhanced Adaptive Designs for Power and Participant Welfare*) study Language Model Enhanced Adaptive Designs for Power and Participant Welfare.

## Our Verified Contribution

1. **Universal Participant-Welfare Allocation Surplus proving adaptive randomization assigning `nInf < nBest` participants to the superior treatment arm inside `nBest + nInf = nTot` achieves strictly positive welfare majority `1 <= nBest - nInf` and exact cohort conservation `nBest + (nTot - nBest) = nTot`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Adaptive Clinical-Trial Welfare Allocation Superior-Arm Majority Bound) (Python `0/0/0`, `673d775d211a62ae`):** exact-Q/integer verification.
