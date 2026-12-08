# Cycle #2070 — Decodability Adjusted Balanced Accuracy Identity & Bounds (`arXiv:2612.11601`)

- **Paper:** Moritz Boos, Elena Mwangi, Suzin You, Maxime Lelièvre, Justin Vasselli, Tobias Murray, Eric Dodge, Oliver G. B. Garrod, *The Decodability Assessment Benchmark: Can Language Models Identify the Words a Learner Cannot Yet Read?*, [`arXiv:2612.11601`](https://arxiv.org/abs/2612.11601) (`cs.CL`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_decodability_adjusted_balanced_accuracy.py`](./verify_decodability_adjusted_balanced_accuracy.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/DecodabilityAdjustedBalancedAccuracy.lean`](./lean/DecodabilityAdjustedBalancedAccuracy.lean)

## Verified Core Results
1. **Adjusted Balanced Accuracy Identity (`decodability_report.tex`):** Exact rational verification that `100(2 * BA - 1) == 100(recall + specificity - 1)` where `BA = (recall + specificity) / 2`, calibrating random coin-flip classifiers (`recall + specificity = 1`) at `0` and perfect classifiers at `100`.
2. **Confusion-Matrix Extremal Bounds:** Exact range enclosure `adj_BA in [-100, 100]` and monotonicity in both `recall` and `specificity`.
