# Parallel Instance Decoding for Language-Guided Localization in Aerial Images (`arXiv:2612.11701`)

- **Cycle:** `#2020` | **Contrib:** `#18531` | **Sweep:** `#20027`
- **Opportunity ID:** `OPP-2026-12-08-20057`
- **Domain:** `Remote-Sensing Grounding & Parallel Decoding (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_pid_parallel_instance_decoding.py`](./verify_pid_parallel_instance_decoding.py) — `CHECKS=39`, `OVERALL: ALL PASS`, `CERT_SHA256=cfde1d5cada9aefa4b11dae9d5b946a89d1b46ac58c6f7dfb4ade86aee9d45c9`
- **Lean 4.36.0 Module:** [`lean/PidParallelInstanceDecoding.lean`](./lean/PidParallelInstanceDecoding.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies parallel vs autoregressive decoding depth bound D_PID <= N*s_box, harmonic F1 AM-HM inequality (P+R)^2 - 4PR = (P-R)^2 >= 0, and TPI*BPS throughput conservation.

- Verified 39 exact-Q decoding depths, harmonic F1 gaps, Acc@tau Markov inequalities tau*Acc@tau <= mIoU, and TPI*BPS throughput identities
- Formalized 20 Init-only Lean 4.36.0 theorems including amHmGapNum_diag, direct_depth_ge_pid_when_scaled, and markov_iou_margin (ALL_ZERO_BAD)
