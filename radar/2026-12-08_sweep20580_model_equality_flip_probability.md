# Sweep #20580 — One Character at a Time: Frustratingly Simple and Cost-Efficient Black-Box Model Equality Testing (`arXiv:2612.11470`, Cycle #2128)

- **Date:** 2026-12-08
- **Paper:** *One Character at a Time: Frustratingly Simple and Cost-Efficient Black-Box Model Equality Testing*, `arXiv:2612.11470` (`Black-Box Model Equality Testing & Softmax Invariance (cs.LG, cs.CR)`)
- **Contribution:** [#18794 — `contributions/2026-12-08_model_equality_flip_probability/NOTE.md`](../contributions/2026-12-08_model_equality_flip_probability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20610` | **Verifier SHA-256:** `f3008ec70eff9c30046d82fba34c270d888818ced52203f4eca7e7e109f1ea67`
- **Verification:** **CLEAN PASS** — `python -W error verify_model_equality_flip_probability.py` -> `CHECKS=7`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ModelEqualityFlipProbability.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 7 exact-Q flip probability pairs and attention logit constant-shift invariance identities
- Formalized 20 Init-only Lean 4.36.0 theorems including logitDiff_shift_inv, flipNum_le_sq, and flipNum_diff_sq_gap (ALL_ZERO_BAD)
