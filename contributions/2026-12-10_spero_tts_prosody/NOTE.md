# Spero-1: An open-weight English text-to-speech system with zero-MOS post-training, defect-gated synthesis, and lossless Triton serving (`arXiv:2612.08475`)

- **Cycle:** `#3297` | **Contrib:** `#25882` | **Sweep:** `#28868`
- **Opportunity ID:** `OPP-2026-12-10-28773`
- **Domain:** `Sound / Computation and Language (cs.SD; cs.CL)`
- **Python Verifier (`-W error`):** [`verify_spero_tts_prosody.py`](./verify_spero_tts_prosody.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=26a7d22102526fba6429129eb87c8946c53088c9f7a253a40157d8837039fee7`
- **Lean 4.36.0 Module:** [`SperoTtsProsody.lean`](./SperoTtsProsody.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies naturalness convex combination S_nat = 319/400 in [0, 1] (eq:snat), clipped prosody reward 133/4000 in [-7/20, 7/20] with zero-sum GRPO advantages (eq:reward-prosody, eq:grpo-adv), and WiSE-FT interpolation + int32 FA2 boundary 2^31 (eq:fa2-overflow).

- Verified 3 exact-Q speech-synthesis RL suites confirming convex naturalness weighting 319/400, clipped prosody rewards 133/4000, and exact 2^31 FA2 serving guard
- Formalized 20 Init-only Lean 4.36.0 theorems including grpo_centered_advantage_sum, wiseft_endpoint_one, and int32_overflow_threshold_pos (ALL_ZERO_BAD)
