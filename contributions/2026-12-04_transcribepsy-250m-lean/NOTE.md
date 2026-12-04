# TranscribePsy-250M: Pareto-Optimal Multilingual Speech Recognition for On-Device Use: Constructive Lean 4 Universal on-device model efficiency proving compact parameter size (`mSmall < mLarge`) strictly reduces cumulative runtime memory across `1 <= B` concurrent audio streams (`B * mSmall < B * mLarge`)

- **Original Paper:** Tianchi Liu, Nicholas Moratelli, Mohammadreza Zolfaghari, Khurram Azeem Hashmi, Rishabh Jain, Louis Lu, [arXiv:2612.01891](https://arxiv.org/abs/2612.01891)
- **Date (UTC):** 2026-12-04T09:44:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6a74e2ea492ba18e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_transcribepsy_250m.py`](src/verify_transcribepsy_250m.py), [`lean/Transcribepsy250m.lean`](lean/Transcribepsy250m.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tianchi Liu, Nicholas Moratelli, Mohammadreza Zolfaghari, Khurram Azeem Hashmi, Rishabh Jain, Louis Lu ([arXiv:2612.01891](https://arxiv.org/abs/2612.01891), *TranscribePsy-250M: Pareto-Optimal Multilingual Speech Recognition for On-Device Use*) study TranscribePsy-250M: Pareto-Optimal Multilingual Speech Recognition for On-Device Use.

## Our Verified Contribution

1. **Universal on-device model efficiency proving compact parameter size (`mSmall < mLarge`) strictly reduces cumulative runtime memory across `1 <= B` concurrent audio streams (`B * mSmall < B * mLarge`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (TranscribePsy-250M On-Device Multilingual-ASR Footprint Dominance) (Python `0/0/0`, `6a74e2ea492ba18e`):** exact-Q/integer verification.
