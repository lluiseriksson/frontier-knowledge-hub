# Sweep #3846 — A transductive framework for boosting zero-shot out-of-distribution detection: Constructive Lean 4 Universal OOD/ID decision-boundary separation proving `sOOD < thr < sID` guarantees at least unit margin on both sides (`2 <= sID - sOOD`) and exact separation additivity `(thr - sOOD) + (sID - thr) = sID - sOOD` (`arXiv:2612.02323`)

- **Date (UTC):** 2026-12-04T09:44:17Z
- **Original author(s):** Matheus V. Todescato, Galadrielle Humblot-Renaux, Thomas B. Moeslund, Joel L. Carbonera ([arXiv:2612.02323](https://arxiv.org/abs/2612.02323))
- **Contribution:** `contributions/2026-12-04_transduct-zs-ood-lean` (#3746)
- **Verification:** Python `0/0/0` (`67bb2724f66260fe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal OOD/ID decision-boundary separation proving `sOOD < thr < sID` guarantees at least unit margin on both sides (`2 <= sID - sOOD`) and exact separation additivity `(thr - sOOD) + (sID - thr) = sID - sOOD` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Transductive Zero-Shot OOD-Detection Threshold-Separation Margin Law) (`0/0/0`):** exact arithmetic audit (`67bb2724f66260fe`).
