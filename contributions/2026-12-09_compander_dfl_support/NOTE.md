# Task- and Domain-Knowledge-Guided Regression Geometry and Scale-Guided Assignment for Industrial Defect Detection (`arXiv:2612.10162`)

- **Cycle:** `#2670` | **Contrib:** `#21905` | **Sweep:** `#24236`
- **Opportunity ID:** `OPP-2026-12-09-24141`
- **Domain:** `Computer Vision & Defect Detection, Compander Regression Geometry (cs.CV, cs.AI)`
- **Python Verifier (`-W error`):** [`verify_compander_dfl_support.py`](./verify_compander_dfl_support.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=25b26368b91ed1109b1b4c4f4a45d7d9c8e003c54f2c85f6ccd1fc4aec1d3c14`
- **Lean 4.36.0 Module:** [`lean/CompanderDflSupport.lean`](./lean/CompanderDflSupport.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies monotonic compander DFL anchor bins tilde_c_k = b_k + eps*k, support floor a_l >= 3, and convex decode bounds in [0, a_l].

- Verified 3 exact-Q compander monotonicity, normalized support [0, a_l], and Jacobian shift checks
- Formalized 20 Init-only Lean 4.36.0 theorems including compander_strict_step, dfl_le_upper_support, and scaled_anchor_strict (ALL_ZERO_BAD)
