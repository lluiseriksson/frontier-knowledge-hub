# Sweep #5822 — Modeling the Classical Side of Fault Tolerance: Compilation and Cycle-Level Simulation for FTQC: Constructive Lean 4 Universal Backlog-Free Decoding Bound proving per-cycle classical decode time `tDec <= tCyc` prevents exponential backlog across `C` QEC cycles (`C * tDec <= C * tCyc`) with exact timing slack `C * (tCyc - tDec)` (`arXiv:2612.05937`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Alexander Knapen, Yuewen Hou, Michael J. Keiser, Chad Rigetti, Gokul Subramanian Ravi ([arXiv:2612.05937](https://arxiv.org/abs/2612.05937))
- **Contribution:** `contributions/2026-12-04_ftqc-class-sim-lean` (#5646)
- **Verification:** Python `0/0/0` (`7982c7b47c2f024c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Backlog-Free Decoding Bound proving per-cycle classical decode time `tDec <= tCyc` prevents exponential backlog across `C` QEC cycles (`C * tDec <= C * tCyc`) with exact timing slack `C * (tCyc - tDec)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (FTQC Classical-Decoder Real-Time Cycle-Budget Law) (`0/0/0`):** exact arithmetic audit (`7982c7b47c2f024c`).
