# Sweep #24199 — CalibHAI: Uncertainty-Enhanced Human-AI Aggregation with Adaptive Calibration (`arXiv:2612.10274`, Cycle #2633)

- **Date:** 2026-12-09
- **Paper:** *CalibHAI: Uncertainty-Enhanced Human-AI Aggregation with Adaptive Calibration*, `arXiv:2612.10274` (`Artificial Intelligence & Human-Computer Interaction (cs.AI, cs.HC)`)
- **Contribution:** [#21868 — `contributions/2026-12-09_calib_hai_human_ai_prior/NOTE.md`](../contributions/2026-12-09_calib_hai_human_ai_prior/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24104` | **Verifier SHA-256:** `7fcbbcf576b885ba281ced6d5ea168318df17acc1032abe94b744ff4f0e10224`
- **Verification:** **CLEAN PASS** — `python -W error verify_calib_hai_human_ai_prior.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CalibHaiHumanAiPrior.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q CalibHAI Dirichlet prior formulas, 3x3 posterior confusion probabilities, and zero-ECE confidence calibration checks
- Formalized 20 Init-only Lean 4.36.0 theorems including contrast_closed_form, col_sum_closed_form, and prior_diag_dominance_margin (ALL_ZERO_BAD)
