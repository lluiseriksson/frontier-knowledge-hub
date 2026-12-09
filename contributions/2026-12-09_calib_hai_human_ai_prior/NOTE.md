# CalibHAI: Uncertainty-Enhanced Human-AI Aggregation with Adaptive Calibration (`arXiv:2612.10274`)

- **Cycle:** `#2633` | **Contrib:** `#21868` | **Sweep:** `#24199`
- **Opportunity ID:** `OPP-2026-12-09-24104`
- **Domain:** `Artificial Intelligence & Human-Computer Interaction (cs.AI, cs.HC)`
- **Python Verifier (`-W error`):** [`verify_calib_hai_human_ai_prior.py`](./verify_calib_hai_human_ai_prior.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7fcbbcf576b885ba281ced6d5ea168318df17acc1032abe94b744ff4f0e10224`
- **Lean 4.36.0 Module:** [`lean/CalibHaiHumanAiPrior.lean`](./lean/CalibHaiHumanAiPrior.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Dirichlet confusion prior closed-form A_diag = (3K+7)/10, column sum (14K-4)/10, and dominance over 3/14 asymptote.

- Verified 3 exact-Q CalibHAI Dirichlet prior formulas, 3x3 posterior confusion probabilities, and zero-ECE confidence calibration checks
- Formalized 20 Init-only Lean 4.36.0 theorems including contrast_closed_form, col_sum_closed_form, and prior_diag_dominance_margin (ALL_ZERO_BAD)
