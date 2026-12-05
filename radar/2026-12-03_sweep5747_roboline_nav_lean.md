# Sweep #5747 — RoboLINE: Learning Interaction-Aware Navigation from Egocentric Human Videos: Constructive Lean 4 Universal Social-Navigation Clearance Margin proving maintaining actual distance `dSafe + dBuf <= dAct` with positive comfort buffer `1 <= dBuf` guarantees strict collision-free separation `dSafe < dAct` and buffer headroom `dBuf <= dAct - dSafe` (`arXiv:2612.06297`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Mingfei Chen, Amrita Mazumdar, Elie Aljalbout, Alperen Degirmenci, Shengze Wang, Claudia D'Arpino, Christian Jacobsen, Yashraj Narang, Eli Shlizerman, Shalini De Mello, Koki Nagano ([arXiv:2612.06297](https://arxiv.org/abs/2612.06297))
- **Contribution:** `contributions/2026-12-04_roboline-nav-lean` (#5571)
- **Verification:** Python `0/0/0` (`04eac233e84898a9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Social-Navigation Clearance Margin proving maintaining actual distance `dSafe + dBuf <= dAct` with positive comfort buffer `1 <= dBuf` guarantees strict collision-free separation `dSafe < dAct` and buffer headroom `dBuf <= dAct - dSafe` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (RoboLINE Interaction-Aware Navigation Human-Clearance Safety Margin) (`0/0/0`):** exact arithmetic audit (`04eac233e84898a9`).
