# ShiftWM-Bench: Planning with Frozen Latent World Models under Hidden Within-Episode Dynamics Shifts: Constructive Lean 4 Universal episode-shift split proving a hidden dynamics switch at step `tSw <= T` partitions any rollout into exact pre-shift nominal steps `tSw` and post-shift mismatched steps `T - tSw` (`tSw + (T - tSw) = T`)

- **Original Paper:** Xu-Jing Ye, Yuan-Gen Wang, [arXiv:2612.01237](https://arxiv.org/abs/2612.01237)
- **Date (UTC):** 2026-12-04T09:45:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b34076a119f6b073`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_shiftwm_ep_shift.py`](src/verify_shiftwm_ep_shift.py), [`lean/ShiftwmEpShift.lean`](lean/ShiftwmEpShift.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xu-Jing Ye, Yuan-Gen Wang ([arXiv:2612.01237](https://arxiv.org/abs/2612.01237), *ShiftWM-Bench: Planning with Frozen Latent World Models under Hidden Within-Episode Dynamics Shifts*) study ShiftWM-Bench: Planning with Frozen Latent World Models under Hidden Within-Episode Dynamics Shifts.

## Our Verified Contribution

1. **Universal episode-shift split proving a hidden dynamics switch at step `tSw <= T` partitions any rollout into exact pre-shift nominal steps `tSw` and post-shift mismatched steps `T - tSw` (`tSw + (T - tSw) = T`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ShiftWM-Bench Within-Episode Dynamics-Shift Horizon Split) (Python `0/0/0`, `b34076a119f6b073`):** exact-Q/integer verification.
