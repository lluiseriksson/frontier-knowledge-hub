# The Decodability Assessment Benchmark: Can Language Models Identify the Words a Learner Cannot Yet Read? (`arXiv:2612.11601`)

- **Cycle:** `#2070` | **Contrib:** `#18736` | **Sweep:** `#20522`
- **Opportunity ID:** `OPP-2026-12-08-20552`
- **Domain:** `Educational NLP & Adjusted Balanced Accuracy (cs.CL)`
- **Python Verifier (`-W error`):** [`verify_decodability_adjusted_balanced_accuracy.py`](./verify_decodability_adjusted_balanced_accuracy.py) — `CHECKS=25`, `OVERALL: ALL PASS`, `CERT_SHA256=81bc8161aa841e794e1f047462073ff57baa688e06d97cf96b35c02097423ac3`
- **Lean 4.36.0 Module:** [`lean/DecodabilityAdjustedBalancedAccuracy.lean`](./lean/DecodabilityAdjustedBalancedAccuracy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies affine equivalence 100(2*BA-1) = 100(recall + specificity - 1), zero chance calibration, and symmetric flip bounds over [-100, 100].

- Verified 25 exact-Q confusion-grid checks over [0,1]^2 proving BA-to-Youden equivalence and exact [-100, 100] bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including adjBaScaled_eq_ba_form, adjBaScaled_chance, and adjBaScaled_swap_flip (ALL_ZERO_BAD)
