# SnapAct: Efficient Visual-Action Memory for Long-Horizon Vision-Language-Action Models: Constructive Lean 4 Universal snapshot-storage reduction theorem proving retaining `k <= T` action keyframes of size `s` reduces memory overhead by exactly `(T - k) * s`

- **Original Paper:** Lufang Chiang, Yu-Cheng Lin, Kang-Shuo Li, Chi-Pin Huang, Fu-En Yang, Yu-Chiang Frank Wang, [arXiv:2612.03522](https://arxiv.org/abs/2612.03522)
- **Date (UTC):** 2026-12-04T02:34:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a354d6759f63e3bf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_snapact_keyframe_red.py`](src/verify_snapact_keyframe_red.py), [`lean/SnapactKeyframeRed.lean`](lean/SnapactKeyframeRed.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lufang Chiang, Yu-Cheng Lin, Kang-Shuo Li, Chi-Pin Huang, Fu-En Yang, Yu-Chiang Frank Wang ([arXiv:2612.03522](https://arxiv.org/abs/2612.03522), *SnapAct: Efficient Visual-Action Memory for Long-Horizon Vision-Language-Action Models*) study SnapAct: Efficient Visual-Action Memory for Long-Horizon Vision-Language-Action Models.

## Our Verified Contribution

1. **Universal snapshot-storage reduction theorem proving retaining `k <= T` action keyframes of size `s` reduces memory overhead by exactly `(T - k) * s` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SnapAct Selective Visual-Action Keyframe Memory Reduction) (Python `0/0/0`, `a354d6759f63e3bf`):** exact-Q/integer verification.
