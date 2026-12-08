# Sweep #20608 — Sensing-Assisted Adaptive Null Steering for Near-Field Physical Layer Security with Distributed ELAAs (`arXiv:2612.11473`, Cycle #2156)

- **Date:** 2026-12-08
- **Paper:** *Sensing-Assisted Adaptive Null Steering for Near-Field Physical Layer Security with Distributed ELAAs*, `arXiv:2612.11473` (`Near-Field Physical Layer Security & Distributed Arrays (eess.SP)`)
- **Contribution:** [#18822 — `contributions/2026-12-08_nearfield_elaa_position_ball/NOTE.md`](../contributions/2026-12-08_nearfield_elaa_position_ball/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20638` | **Verifier SHA-256:** `722fb3b91ba8453ccf54980e09a0c77cbb7587ef260c161c03e51dec9237a9c9`
- **Verification:** **CLEAN PASS** — `python -W error verify_nearfield_elaa_position_ball.py` -> `CHECKS=4`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NearfieldElaaPositionBall.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 4 exact-Q ELAA array partitioning invariants and quadratic position-error slack guarantees
- Formalized 20 Init-only Lean 4.36.0 theorems including ballSlack_nonneg, arrayTotal_2_4_match, and sqErr2_mono_nonneg (ALL_ZERO_BAD)
