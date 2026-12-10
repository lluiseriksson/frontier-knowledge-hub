# Sweep #26768 — Tight correlation bound for Majority (`arXiv:2612.09371`, Cycle #2977)

- **Date:** 2026-12-10
- **Paper:** *Tight correlation bound for Majority*, `arXiv:2612.09371` (`Computational Complexity & Boolean Analysis (cs.CC)`)
- **Contribution:** [#24122 — `contributions/2026-12-10_tight_majority_correlation/NOTE.md`](../contributions/2026-12-10_tight_majority_correlation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26673` | **Verifier SHA-256:** `fc2f3b6475524db9b0ec96bec14e106596750cebe6b57eac12a2d983acb205c0`
- **Verification:** **CLEAN PASS** — `python -W error verify_tight_majority_corr.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TightMajorityCorrelation.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q/combinatorial suites covering ballot counts, Lucas dyadic binomial parity for m=1..4, and exact M/B union upper bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including mistake_ratio_step_lt_one, union_bound_denom_compare, and product_union_bound_two (ALL_ZERO_BAD)
