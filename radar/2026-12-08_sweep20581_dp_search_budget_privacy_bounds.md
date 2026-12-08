# Sweep #20581 — Syntheto: Optimizing the Utility of Differentially Private Synthetic Text with Pipeline Search (`arXiv:2612.11466`, Cycle #2129)

- **Date:** 2026-12-08
- **Paper:** *Syntheto: Optimizing the Utility of Differentially Private Synthetic Text with Pipeline Search*, `arXiv:2612.11466` (`Differential Privacy Search & Synthetic Text Calibration (cs.CR, cs.CL, stat.ML)`)
- **Contribution:** [#18795 — `contributions/2026-12-08_dp_search_budget_privacy_bounds/NOTE.md`](../contributions/2026-12-08_dp_search_budget_privacy_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20611` | **Verifier SHA-256:** `b2cde7aa2282e9f535ad3725e2f6c0648a17f2a9800f303abe44f14f51361979`
- **Verification:** **CLEAN PASS** — `python -W error verify_dp_search_budget_privacy_bounds.py` -> `CHECKS=7`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DpSearchBudgetPrivacyBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 7 exact-Q truncated stopping expectations and DP pipeline search delta composition bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including deltaComp_ge_dc, ratio_sandwich_gap, and proposal_ratio_trans (ALL_ZERO_BAD)
