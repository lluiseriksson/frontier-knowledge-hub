# Sweep #20522 — The Decodability Assessment Benchmark: Can Language Models Identify the Words a Learner Cannot Yet Read? (`arXiv:2612.11601`, Cycle #2070)

- **Date:** 2026-12-08
- **Paper:** *The Decodability Assessment Benchmark: Can Language Models Identify the Words a Learner Cannot Yet Read?*, `arXiv:2612.11601` (`Educational NLP & Adjusted Balanced Accuracy (cs.CL)`)
- **Contribution:** [#18736 — `contributions/2026-12-08_decodability_adjusted_balanced_accuracy/NOTE.md`](../contributions/2026-12-08_decodability_adjusted_balanced_accuracy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20552` | **Verifier SHA-256:** `81bc8161aa841e794e1f047462073ff57baa688e06d97cf96b35c02097423ac3`
- **Verification:** **CLEAN PASS** — `python -W error verify_decodability_adjusted_balanced_accuracy.py` -> `CHECKS=25`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DecodabilityAdjustedBalancedAccuracy.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 25 exact-Q confusion-grid checks over [0,1]^2 proving BA-to-Youden equivalence and exact [-100, 100] bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including adjBaScaled_eq_ba_form, adjBaScaled_chance, and adjBaScaled_swap_flip (ALL_ZERO_BAD)
