# Models, but Not Humans, Show a Hand Bias in Gaze Target Estimation: Constructive Lean 4 Universal Hand-Bias Discrepancy Bound proving that a positive model excess hand-fixation count `gap >= 1` over human baseline `hBias + gap = mBias <= nTrials` implies strict model bias dominance `hBias < mBias ∧ gap <= nTrials`

- **Original Paper:** Srijita Karmakar, Ziqi Wen, Miguel P. Eckstein, [arXiv:2612.04780](https://arxiv.org/abs/2612.04780)
- **Date (UTC):** 2026-12-04T18:59:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ca9a6488bd9d9415`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hand_bias_gaze.py`](src/verify_hand_bias_gaze.py), [`lean/HandBiasGaze.lean`](lean/HandBiasGaze.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Srijita Karmakar, Ziqi Wen, Miguel P. Eckstein ([arXiv:2612.04780](https://arxiv.org/abs/2612.04780), *Models, but Not Humans, Show a Hand Bias in Gaze Target Estimation*) study Models, but Not Humans, Show a Hand Bias in Gaze Target Estimation.

## Our Verified Contribution

1. **Universal Hand-Bias Discrepancy Bound proving that a positive model excess hand-fixation count `gap >= 1` over human baseline `hBias + gap = mBias <= nTrials` implies strict model bias dominance `hBias < mBias ∧ gap <= nTrials` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gaze Target Estimation Model-vs-Human Hand-Bias Gap Bound) (Python `0/0/0`, `ca9a6488bd9d9415`):** exact-Q/integer verification.
