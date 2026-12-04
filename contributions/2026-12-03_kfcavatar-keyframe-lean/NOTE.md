# KFCAvatar: Training-Free Keyframe Control for Talking Avatar Generation: Constructive Lean 4 Universal keyframe-interval conservation proving inserting a pose-controlled keyframe at `t0 <= tk <= t1` partitions the talking-avatar motion span additively with zero frame drift (`(tk - t0) + (t1 - tk) = t1 - t0`)

- **Original Paper:** Yu Zhang, Yuwang Wang, Zhiping Qiu, Jianhua Tao, Honglei Guo, Tao Yu, [arXiv:2612.03219](https://arxiv.org/abs/2612.03219)
- **Date (UTC):** 2026-12-04T04:51:15Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`52568d94257bd56d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_kfcavatar_keyframe.py`](src/verify_kfcavatar_keyframe.py), [`lean/KfcavatarKeyframe.lean`](lean/KfcavatarKeyframe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yu Zhang, Yuwang Wang, Zhiping Qiu, Jianhua Tao, Honglei Guo, Tao Yu ([arXiv:2612.03219](https://arxiv.org/abs/2612.03219), *KFCAvatar: Training-Free Keyframe Control for Talking Avatar Generation*) study KFCAvatar: Training-Free Keyframe Control for Talking Avatar Generation.

## Our Verified Contribution

1. **Universal keyframe-interval conservation proving inserting a pose-controlled keyframe at `t0 <= tk <= t1` partitions the talking-avatar motion span additively with zero frame drift (`(tk - t0) + (t1 - tk) = t1 - t0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (KFCAvatar Timestamp-Aligned Keyframe Interval Conservation) (Python `0/0/0`, `52568d94257bd56d`):** exact-Q/integer verification.
