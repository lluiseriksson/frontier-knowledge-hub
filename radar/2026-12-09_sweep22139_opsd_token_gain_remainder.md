# Sweep #22139 — Meta-Learning for Token-level Visual Evidence Selection in On-Policy Self-Distillation (`arXiv:2612.10933`, Cycle #2352)

- **Date:** 2026-12-09
- **Paper:** *Meta-Learning for Token-level Visual Evidence Selection in On-Policy Self-Distillation*, `arXiv:2612.10933` (`Token-Level On-Policy Self-Distillation & Meta-Learning (cs.CV)`)
- **Contribution:** [#20088 — `contributions/2026-12-09_opsd_token_gain_remainder/NOTE.md`](../contributions/2026-12-09_opsd_token_gain_remainder/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22169` | **Verifier SHA-256:** `329bcda0cd5989e6a308098ea570c71480dee7e1ba5a778fd5dc8ce1f6a11e88`
- **Verification:** **CLEAN PASS** — `python -W error verify_opsd_token_gain_remainder.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true OpsdTokenGainRemainder.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q paired gain telescoping, Taylor remainder enclosure, and cross-step quadratic bound certificates
- Formalized 20 Init-only Lean 4.36.0 theorems including stepGain_decompose, remBound2_ge_cross, and remBound2_scale_steps (ALL_ZERO_BAD)
