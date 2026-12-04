# Localized Hebbian Learning Stability of Large-Scale On-line Active Learning Systems: Constructive Lean 4 Universal Hebbian Update Stability Bound proving that under damped local update `dw' <= dw` with safe envelope `wCur + dw <= wMax`, updated synaptic weight stays strictly bounded `wCur + dw' <= wMax`

- **Original Paper:** Shuiwen Shen, Xiaodong Zhu, Honglei Zhang, Shangdong Yang, Yan Xiao, Qiong-zhong Chen, Zhihui Lin, Shubao Zhang, [arXiv:2612.05101](https://arxiv.org/abs/2612.05101)
- **Date (UTC):** 2026-12-04T19:00:14Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dcb3927c93e933b5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hebb_stab_active.py`](src/verify_hebb_stab_active.py), [`lean/HebbStabActive.lean`](lean/HebbStabActive.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shuiwen Shen, Xiaodong Zhu, Honglei Zhang, Shangdong Yang, Yan Xiao, Qiong-zhong Chen, Zhihui Lin, Shubao Zhang ([arXiv:2612.05101](https://arxiv.org/abs/2612.05101), *Localized Hebbian Learning Stability of Large-Scale On-line Active Learning Systems*) study Localized Hebbian Learning Stability of Large-Scale On-line Active Learning Systems.

## Our Verified Contribution

1. **Universal Hebbian Update Stability Bound proving that under damped local update `dw' <= dw` with safe envelope `wCur + dw <= wMax`, updated synaptic weight stays strictly bounded `wCur + dw' <= wMax` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Localized Hebbian On-Line Active-Learning Weight-Envelope Stability Bound) (Python `0/0/0`, `dcb3927c93e933b5`):** exact-Q/integer verification.
