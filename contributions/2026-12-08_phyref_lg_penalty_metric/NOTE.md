# PhyRef: Referring to Interactive Objects Following Specific Physics Laws in Videos (`arXiv:2612.11192`)

- **Cycle:** `#2247` | **Contrib:** `#19183` | **Sweep:** `#21144`
- **Opportunity ID:** `OPP-2026-12-08-21174`
- **Domain:** `Physics-Guided Video Object Referring Metrics (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_phyref_lg_penalty_metric.py`](./verify_phyref_lg_penalty_metric.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6860ffeaf753529620f9205dd608b027688ba663935adcb2b918e13220dd2eda`
- **Lean 4.36.0 Module:** [`lean/PhyrefLgPenaltyMetric.lean`](./lean/PhyrefLgPenaltyMetric.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies PhyRef false-positive penalized score J&F_LG = J&F_present*(1 - N_fp/T), clean conservation identity, and deficit monotonicity.

- Verified 3 exact-Q PhyRef evaluation horizons confirming zero-FP saturation and exact false-positive penalty decomposition
- Formalized 20 Init-only Lean 4.36.0 theorems including fpPenalty_conservation, jfLgNum_le_clean, and jfLgNum_scale_frames (ALL_ZERO_BAD)
