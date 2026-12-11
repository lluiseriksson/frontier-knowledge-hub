# Sweep #30414 — FACT: Curating Learned Dynamics for MPPI When Most Logs Are Wrong (`arXiv:2612.17272`, Cycle #3508)

- **Date:** 2026-12-11
- **Paper:** *FACT: Curating Learned Dynamics for MPPI When Most Logs Are Wrong*, `arXiv:2612.17272` (`Robotics (cs.RO)`)
- **Contribution:** [#27263 — `contributions/2026-12-11_fact_mppi_log_curation/NOTE.md`](../contributions/2026-12-11_fact_mppi_log_curation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30319` | **Verifier SHA-256:** `8ea29778f2114c392619e5f929752c7ab6533352f1e7fa07c4ac09e1159fafa8`
- **Verification:** **CLEAN PASS** — `python -W error verify_fact_mppi_log_curation.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FactMppiLogCuration.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q robot-curation suites confirming fixed-weight retention positive remainder, 959-permille crash drop, and uniform 3,240-dive superiority
- Formalized 20 Init-only Lean 4.36.0 theorems including majority_threshold_exceeded, weighted_fault_denominator_grows, and fact_beats_reweighting_uniformly (ALL_ZERO_BAD)
