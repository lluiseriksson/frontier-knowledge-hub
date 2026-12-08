# Sweep #20027 — Parallel Instance Decoding for Language-Guided Localization in Aerial Images (`arXiv:2612.11701`, Cycle #2020)

- **Date:** 2026-12-08
- **Paper:** *Parallel Instance Decoding for Language-Guided Localization in Aerial Images*, `arXiv:2612.11701` (`Remote-Sensing Grounding & Parallel Decoding (cs.CV)`)
- **Contribution:** [#18531 — `contributions/2026-12-08_pid_parallel_instance_decoding/NOTE.md`](../contributions/2026-12-08_pid_parallel_instance_decoding/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20057` | **Verifier SHA-256:** `cfde1d5cada9aefa4b11dae9d5b946a89d1b46ac58c6f7dfb4ade86aee9d45c9`
- **Verification:** **CLEAN PASS** — `python -W error verify_pid_parallel_instance_decoding.py` -> `CHECKS=39`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PidParallelInstanceDecoding.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 39 exact-Q decoding depths, harmonic F1 gaps, Acc@tau Markov inequalities tau*Acc@tau <= mIoU, and TPI*BPS throughput identities
- Formalized 20 Init-only Lean 4.36.0 theorems including amHmGapNum_diag, direct_depth_ge_pid_when_scaled, and markov_iou_margin (ALL_ZERO_BAD)
