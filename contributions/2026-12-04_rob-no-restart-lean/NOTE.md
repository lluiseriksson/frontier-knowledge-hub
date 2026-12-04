# Robots Should Not Start Over: Constructive Lean 4 Universal Recovery-vs-Restart Dominance proving that whenever local failure recovery `tRec` takes fewer steps than re-executing completed progress `tProg` (`tRec < tProg`), in-place recovery `tProg + tRec` strictly beats resetting from scratch `tProg + tProg`

- **Original Paper:** Zeyu Lou, Yanhong Zeng, Shaohan Yu, Yong Wang, Ken Li, Jiazhe Wei, Wende Tan, Yujun Shen, Yukang Cao, Chenyang Si, [arXiv:2612.05284](https://arxiv.org/abs/2612.05284)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d780f62e5d0f8f18`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rob_no_restart.py`](src/verify_rob_no_restart.py), [`lean/RobNoRestart.lean`](lean/RobNoRestart.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zeyu Lou, Yanhong Zeng, Shaohan Yu, Yong Wang, Ken Li, Jiazhe Wei, Wende Tan, Yujun Shen, Yukang Cao, Chenyang Si ([arXiv:2612.05284](https://arxiv.org/abs/2612.05284), *Robots Should Not Start Over*) study Robots Should Not Start Over.

## Our Verified Contribution

1. **Universal Recovery-vs-Restart Dominance proving that whenever local failure recovery `tRec` takes fewer steps than re-executing completed progress `tProg` (`tRec < tProg`), in-place recovery `tProg + tRec` strictly beats resetting from scratch `tProg + tProg` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Robots Should Not Start Over In-Place Recovery vs Full-Restart Latency Dominance) (Python `0/0/0`, `d780f62e5d0f8f18`):** exact-Q/integer verification.
