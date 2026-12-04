# Dr.EMO: De-biased Reward Optimization for Emotionally Expressive Text-to-Speech: Constructive Lean 4 Universal reward-debiasing invariance proving subtracting an additive prosodic bias `b` from paired integer reward estimates preserves their exact preference margin (`(rPos - b) - (rNeg - b) = rPos - rNeg`)

- **Original Paper:** Haishu Zhao, Yuan Ge, Bingsen Zhou, Bingyu Liu, AoKai Hao, Kaiyang Ye, [arXiv:2612.01849](https://arxiv.org/abs/2612.01849)
- **Date (UTC):** 2026-12-04T09:44:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8260db8792f565fe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dremo_debias_rew.py`](src/verify_dremo_debias_rew.py), [`lean/DremoDebiasRew.lean`](lean/DremoDebiasRew.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haishu Zhao, Yuan Ge, Bingsen Zhou, Bingyu Liu, AoKai Hao, Kaiyang Ye ([arXiv:2612.01849](https://arxiv.org/abs/2612.01849), *Dr.EMO: De-biased Reward Optimization for Emotionally Expressive Text-to-Speech*) study Dr.EMO: De-biased Reward Optimization for Emotionally Expressive Text-to-Speech.

## Our Verified Contribution

1. **Universal reward-debiasing invariance proving subtracting an additive prosodic bias `b` from paired integer reward estimates preserves their exact preference margin (`(rPos - b) - (rNeg - b) = rPos - rNeg`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Dr.EMO De-Biased Emotional-TTS Reward Margin Invariance) (Python `0/0/0`, `8260db8792f565fe`):** exact-Q/integer verification.
