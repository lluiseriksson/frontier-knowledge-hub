# Sweep #3169 — KFCAvatar: Training-Free Keyframe Control for Talking Avatar Generation: Constructive Lean 4 Universal keyframe-interval conservation proving inserting a pose-controlled keyframe at `t0 <= tk <= t1` partitions the talking-avatar motion span additively with zero frame drift (`(tk - t0) + (t1 - tk) = t1 - t0`) (`arXiv:2612.03219`)

- **Date (UTC):** 2026-12-04T04:51:15Z
- **Original author(s):** Yu Zhang, Yuwang Wang, Zhiping Qiu, Jianhua Tao, Honglei Guo, Tao Yu ([arXiv:2612.03219](https://arxiv.org/abs/2612.03219))
- **Contribution:** `contributions/2026-12-03_kfcavatar-keyframe-lean` (#3078)
- **Verification:** Python `0/0/0` (`52568d94257bd56d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal keyframe-interval conservation proving inserting a pose-controlled keyframe at `t0 <= tk <= t1` partitions the talking-avatar motion span additively with zero frame drift (`(tk - t0) + (t1 - tk) = t1 - t0`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (KFCAvatar Timestamp-Aligned Keyframe Interval Conservation) (`0/0/0`):** exact arithmetic audit (`52568d94257bd56d`).
