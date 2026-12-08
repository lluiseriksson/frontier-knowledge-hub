# Syntheto: Optimizing the Utility of Differentially Private Synthetic Text with Pipeline Search (`arXiv:2612.11466`)

- **Cycle:** `#2129` | **Contrib:** `#18795` | **Sweep:** `#20581`
- **Opportunity ID:** `OPP-2026-12-08-20611`
- **Domain:** `Differential Privacy Search & Synthetic Text Calibration (cs.CR, cs.CL, stat.ML)`
- **Python Verifier (`-W error`):** [`verify_dp_search_budget_privacy_bounds.py`](./verify_dp_search_budget_privacy_bounds.py) — `CHECKS=7`, `OVERALL: ALL PASS`, `CERT_SHA256=b2cde7aa2282e9f535ad3725e2f6c0648a17f2a9800f303abe44f14f51361979`
- **Lean 4.36.0 Module:** [`lean/DpSearchBudgetPrivacyBounds.lean`](./lean/DpSearchBudgetPrivacyBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies truncated geometric search expectation E[K] in [1, eta], proposal likelihood ratio band c*pi0 <= pi_j <= C*pi0, and delta composition m C delta_c.

- Verified 7 exact-Q truncated stopping expectations and DP pipeline search delta composition bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including deltaComp_ge_dc, ratio_sandwich_gap, and proposal_ratio_trans (ALL_ZERO_BAD)
