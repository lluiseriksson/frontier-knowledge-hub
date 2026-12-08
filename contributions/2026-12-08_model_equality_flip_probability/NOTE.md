# One Character at a Time: Frustratingly Simple and Cost-Efficient Black-Box Model Equality Testing (`arXiv:2612.11470`)

- **Cycle:** `#2128` | **Contrib:** `#18794` | **Sweep:** `#20580`
- **Opportunity ID:** `OPP-2026-12-08-20610`
- **Domain:** `Black-Box Model Equality Testing & Softmax Invariance (cs.LG, cs.CR)`
- **Python Verifier (`-W error`):** [`verify_model_equality_flip_probability.py`](./verify_model_equality_flip_probability.py) — `CHECKS=7`, `OVERALL: ALL PASS`, `CERT_SHA256=f3008ec70eff9c30046d82fba34c270d888818ced52203f4eca7e7e109f1ea67`
- **Lean 4.36.0 Module:** [`lean/ModelEqualityFlipProbability.lean`](./lean/ModelEqualityFlipProbability.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies paired Bernoulli disagreement rate r in [0, 1], squared separation bound r >= (p0 - p1)^2, and column-shift softmax logit invariance.

- Verified 7 exact-Q flip probability pairs and attention logit constant-shift invariance identities
- Formalized 20 Init-only Lean 4.36.0 theorems including logitDiff_shift_inv, flipNum_le_sq, and flipNum_diff_sq_gap (ALL_ZERO_BAD)
