# Reward Fine-tuning of One-step Generators via Backward Drifting: Constructive Lean 4 Universal multi-step backward-drifting reward gain proving nonnegative reward increments `g1, g2 >= 0` (with `1 <= g1 + g2`) strictly elevate one-step generator alignment `r0 < r0 + g1 + g2`

- **Original Paper:** Jiwoo Yoon, Hyunsoo Song, Hoseong Hwang, Jaehoon Hahm, Kyumin Choi, Minjung Gim, [arXiv:2612.03760](https://arxiv.org/abs/2612.03760)
- **Date (UTC):** 2026-12-04T04:50:52Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f274f09314f8ce2f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_backdrift_1step_r.py`](src/verify_backdrift_1step_r.py), [`lean/Backdrift1stepR.lean`](lean/Backdrift1stepR.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiwoo Yoon, Hyunsoo Song, Hoseong Hwang, Jaehoon Hahm, Kyumin Choi, Minjung Gim ([arXiv:2612.03760](https://arxiv.org/abs/2612.03760), *Reward Fine-tuning of One-step Generators via Backward Drifting*) study Reward Fine-tuning of One-step Generators via Backward Drifting.

## Our Verified Contribution

1. **Universal multi-step backward-drifting reward gain proving nonnegative reward increments `g1, g2 >= 0` (with `1 <= g1 + g2`) strictly elevate one-step generator alignment `r0 < r0 + g1 + g2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Backward-Drifting One-Step Generator Reward-Alignment Monotonicity) (Python `0/0/0`, `f274f09314f8ce2f`):** exact-Q/integer verification.
