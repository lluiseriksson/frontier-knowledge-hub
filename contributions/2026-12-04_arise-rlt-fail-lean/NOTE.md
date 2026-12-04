# ARISE: Understanding Failure Modes and Improving the Performance of RLT in Practice: Constructive Lean 4 Universal RLT Failure-Resolution Conservation proving repairing `fix >= 1` (`fix <= f0`) diagnosed failure cases strictly lowers remaining failures `f0 - fix < f0` and strictly boosts passes `p0 < p0 + fix` with conserved benchmark size

- **Original Paper:** Junyu Lu, Jinwei Liu, Shichao Weng, Yuhua Zhou, Cheng Qian, Haojie Luo, Wantong Zhang, Zhiqiang Wang, Zixuan Feng, Rongfeng Wang, Chuan Xiao, Shuyuan Zheng, Jinwei Du, Tiancheng Feng, Guanwu Li, [arXiv:2612.05720](https://arxiv.org/abs/2612.05720)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fcc274be8ccb74fa`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_arise_rlt_fail.py`](src/verify_arise_rlt_fail.py), [`lean/AriseRltFail.lean`](lean/AriseRltFail.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Junyu Lu, Jinwei Liu, Shichao Weng, Yuhua Zhou, Cheng Qian, Haojie Luo, Wantong Zhang, Zhiqiang Wang, Zixuan Feng, Rongfeng Wang, Chuan Xiao, Shuyuan Zheng, Jinwei Du, Tiancheng Feng, Guanwu Li ([arXiv:2612.05720](https://arxiv.org/abs/2612.05720), *ARISE: Understanding Failure Modes and Improving the Performance of RLT in Practice*) study ARISE: Understanding Failure Modes and Improving the Performance of RLT in Practice.

## Our Verified Contribution

1. **Universal RLT Failure-Resolution Conservation proving repairing `fix >= 1` (`fix <= f0`) diagnosed failure cases strictly lowers remaining failures `f0 - fix < f0` and strictly boosts passes `p0 < p0 + fix` with conserved benchmark size (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ARISE RLT Failure-Mode Mitigation Pass-Count Lift) (Python `0/0/0`, `fcc274be8ccb74fa`):** exact-Q/integer verification.
