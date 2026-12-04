# Sweep #5265 — Robots Should Not Start Over: Constructive Lean 4 Universal Recovery-vs-Restart Dominance proving that whenever local failure recovery `tRec` takes fewer steps than re-executing completed progress `tProg` (`tRec < tProg`), in-place recovery `tProg + tRec` strictly beats resetting from scratch `tProg + tProg` (`arXiv:2612.05284`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Zeyu Lou, Yanhong Zeng, Shaohan Yu, Yong Wang, Ken Li, Jiazhe Wei, Wende Tan, Yujun Shen, Yukang Cao, Chenyang Si ([arXiv:2612.05284](https://arxiv.org/abs/2612.05284))
- **Contribution:** `contributions/2026-12-04_rob-no-restart-lean` (#5101)
- **Verification:** Python `0/0/0` (`d780f62e5d0f8f18`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Recovery-vs-Restart Dominance proving that whenever local failure recovery `tRec` takes fewer steps than re-executing completed progress `tProg` (`tRec < tProg`), in-place recovery `tProg + tRec` strictly beats resetting from scratch `tProg + tProg` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Robots Should Not Start Over In-Place Recovery vs Full-Restart Latency Dominance) (`0/0/0`):** exact arithmetic audit (`d780f62e5d0f8f18`).
