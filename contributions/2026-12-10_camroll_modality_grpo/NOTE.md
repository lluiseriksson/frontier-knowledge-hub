# Learning to Reason over Long-Horizon Personal Visual Data (`arXiv:2612.15482`)

- **Cycle:** `#3365` | **Contrib:** `#26300` | **Sweep:** `#29381`
- **Opportunity ID:** `OPP-2026-12-10-29286`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_camroll_modality_grpo.py`](./verify_camroll_modality_grpo.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9d748d80f3b34cd15801bcbc015b514d0908ddde1ce31e4a2ea0f537eb37fe3f`
- **Lean 4.36.0 Module:** [`CamrollModalityGrpo.lean`](./CamrollModalityGrpo.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies modality-aware GRPO zero-sum advantage sum A_i^modality = 0 and gap scaling g = 2/5 (eq:modality-grpo), vanilla GRPO recovery at g = 0, and 17040/213 = 80 QAs per user across 167286 photos.

- Verified 3 exact-Q multimodal RL suites confirming modality-weighted GRPO zero-sum invariance, zero-gap baseline fallback, and benchmark cardinality
- Formalized 20 Init-only Lean 4.36.0 theorems including modality_grpo_zero_sum_pair, positive_gap_amplifies_advantage, and qas_per_user_exact_eighty (ALL_ZERO_BAD)
