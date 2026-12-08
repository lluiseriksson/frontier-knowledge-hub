# Sweep #21144 — PhyRef: Referring to Interactive Objects Following Specific Physics Laws in Videos (`arXiv:2612.11192`, Cycle #2247)

- **Date:** 2026-12-08
- **Paper:** *PhyRef: Referring to Interactive Objects Following Specific Physics Laws in Videos*, `arXiv:2612.11192` (`Physics-Guided Video Object Referring Metrics (cs.CV)`)
- **Contribution:** [#19183 — `contributions/2026-12-08_phyref_lg_penalty_metric/NOTE.md`](../contributions/2026-12-08_phyref_lg_penalty_metric/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-21174` | **Verifier SHA-256:** `6860ffeaf753529620f9205dd608b027688ba663935adcb2b918e13220dd2eda`
- **Verification:** **CLEAN PASS** — `python -W error verify_phyref_lg_penalty_metric.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PhyrefLgPenaltyMetric.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q PhyRef evaluation horizons confirming zero-FP saturation and exact false-positive penalty decomposition
- Formalized 20 Init-only Lean 4.36.0 theorems including fpPenalty_conservation, jfLgNum_le_clean, and jfLgNum_scale_frames (ALL_ZERO_BAD)
