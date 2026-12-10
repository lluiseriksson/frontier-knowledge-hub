# Sweep #28868 — Spero-1: An open-weight English text-to-speech system with zero-MOS post-training, defect-gated synthesis, and lossless Triton serving (`arXiv:2612.08475`, Cycle #3297)

- **Date:** 2026-12-10
- **Paper:** *Spero-1: An open-weight English text-to-speech system with zero-MOS post-training, defect-gated synthesis, and lossless Triton serving*, `arXiv:2612.08475` (`Sound / Computation and Language (cs.SD; cs.CL)`)
- **Contribution:** [#25882 — `contributions/2026-12-10_spero_tts_prosody/NOTE.md`](../contributions/2026-12-10_spero_tts_prosody/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28773` | **Verifier SHA-256:** `26a7d22102526fba6429129eb87c8946c53088c9f7a253a40157d8837039fee7`
- **Verification:** **CLEAN PASS** — `python -W error verify_spero_tts_prosody.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SperoTtsProsody.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q speech-synthesis RL suites confirming convex naturalness weighting 319/400, clipped prosody rewards 133/4000, and exact 2^31 FA2 serving guard
- Formalized 20 Init-only Lean 4.36.0 theorems including grpo_centered_advantage_sum, wiseft_endpoint_one, and int32_overflow_threshold_pos (ALL_ZERO_BAD)
