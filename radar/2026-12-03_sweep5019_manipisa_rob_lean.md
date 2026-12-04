# Sweep #5019 — Lower Cost, Better Actions: ManipISA for Open-Weight Robot Agents: Constructive Lean 4 Universal Action-ISA Token Savings proving encoding a trajectory with `tIsa` macro-ISA tokens instead of `tRaw = tIsa + tSave` low-level tokens (`1 <= tSave`) across `nEp >= 1` episodes strictly reduces inference cost `nEp * tIsa < nEp * tRaw` (`arXiv:2612.05002`)

- **Date (UTC):** 2026-12-04T18:59:56Z
- **Original author(s):** Lei Ye, Xin Li, Annan Wang, Zunhan Wang, Lei Yang, Ziying Song, Jingyang Hu, Xiaotian Chen, Kehua Yang, Chau Yuen, Jie Xiong, Hongbo Jiang ([arXiv:2612.05002](https://arxiv.org/abs/2612.05002))
- **Contribution:** `contributions/2026-12-04_manipisa-rob-lean` (#4873)
- **Verification:** Python `0/0/0` (`ec6ee10ee9b459a2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Action-ISA Token Savings proving encoding a trajectory with `tIsa` macro-ISA tokens instead of `tRaw = tIsa + tSave` low-level tokens (`1 <= tSave`) across `nEp >= 1` episodes strictly reduces inference cost `nEp * tIsa < nEp * tRaw` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (ManipISA Robot-Action ISA Token-Compression Cost Bound) (`0/0/0`):** exact arithmetic audit (`ec6ee10ee9b459a2`).
