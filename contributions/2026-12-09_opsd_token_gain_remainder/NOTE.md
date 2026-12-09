# Meta-Learning for Token-level Visual Evidence Selection in On-Policy Self-Distillation (`arXiv:2612.10933`)

- **Cycle:** `#2352` | **Contrib:** `#20088` | **Sweep:** `#22139`
- **Opportunity ID:** `OPP-2026-12-09-22169`
- **Domain:** `Token-Level On-Policy Self-Distillation & Meta-Learning (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_opsd_token_gain_remainder.py`](./verify_opsd_token_gain_remainder.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=329bcda0cd5989e6a308098ea570c71480dee7e1ba5a778fd5dc8ce1f6a11e88`
- **Lean 4.36.0 Module:** [`lean/OpsdTokenGainRemainder.lean`](./lean/OpsdTokenGainRemainder.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies OPSD paired virtual-step gain telescoping R(theta^on) - R(theta) = Delta + [R(theta^off) - R(theta)] and L_R quadratic smoothness remainder.

- Verified 3 exact-Q paired gain telescoping, Taylor remainder enclosure, and cross-step quadratic bound certificates
- Formalized 20 Init-only Lean 4.36.0 theorems including stepGain_decompose, remBound2_ge_cross, and remBound2_scale_steps (ALL_ZERO_BAD)
