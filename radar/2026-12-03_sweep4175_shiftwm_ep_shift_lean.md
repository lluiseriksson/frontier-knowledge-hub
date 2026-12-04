# Sweep #4175 — ShiftWM-Bench: Planning with Frozen Latent World Models under Hidden Within-Episode Dynamics Shifts: Constructive Lean 4 Universal episode-shift split proving a hidden dynamics switch at step `tSw <= T` partitions any rollout into exact pre-shift nominal steps `tSw` and post-shift mismatched steps `T - tSw` (`tSw + (T - tSw) = T`) (`arXiv:2612.01237`)

- **Date (UTC):** 2026-12-04T09:45:30Z
- **Original author(s):** Xu-Jing Ye, Yuan-Gen Wang ([arXiv:2612.01237](https://arxiv.org/abs/2612.01237))
- **Contribution:** `contributions/2026-12-04_shiftwm-ep-shift-lean` (#4075)
- **Verification:** Python `0/0/0` (`b34076a119f6b073`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal episode-shift split proving a hidden dynamics switch at step `tSw <= T` partitions any rollout into exact pre-shift nominal steps `tSw` and post-shift mismatched steps `T - tSw` (`tSw + (T - tSw) = T`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (ShiftWM-Bench Within-Episode Dynamics-Shift Horizon Split) (`0/0/0`):** exact arithmetic audit (`b34076a119f6b073`).
