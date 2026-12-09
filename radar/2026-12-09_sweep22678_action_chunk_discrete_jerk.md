# Sweep #22678 — How Smooth Can Real-Time Action Chunking Be? Success--Smoothness Trade-offs of Inference-Time Guidance (`arXiv:2612.10747`, Cycle #2446)

- **Date:** 2026-12-09
- **Paper:** *How Smooth Can Real-Time Action Chunking Be? Success--Smoothness Trade-offs of Inference-Time Guidance*, `arXiv:2612.10747` (`Real-Time Robotic Action Chunking Jerk Smoothness (cs.RO)`)
- **Contribution:** [#20572 — `contributions/2026-12-09_action_chunk_discrete_jerk/NOTE.md`](../contributions/2026-12-09_action_chunk_discrete_jerk/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22268` | **Verifier SHA-256:** `0097d00721872726f43f411deb9a5a2b8ceb27352da48ccb0e87a418993ffb96`
- **Verification:** **CLEAN PASS** — `python -W error verify_action_chunk_discrete_jerk.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ActionChunkDiscreteJerk.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q quadratic trajectory jerk annihilation, cubic constant response 6*a3, and shift invariance checks
- Formalized 20 Init-only Lean 4.36.0 theorems including jerk_quadratic_zero, jerk_cubic_term, and jerk_zero_pair_diff (ALL_ZERO_BAD)
