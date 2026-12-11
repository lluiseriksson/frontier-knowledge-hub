# FACT: Curating Learned Dynamics for MPPI When Most Logs Are Wrong (`arXiv:2612.17272`)

- **Cycle:** `#3508` | **Contrib:** `#27263` | **Sweep:** `#30414`
- **Opportunity ID:** `OPP-2026-12-11-30319`
- **Domain:** `Robotics (cs.RO)`
- **Python Verifier (`-W error`):** [`verify_fact_mppi_log_curation.py`](./verify_fact_mppi_log_curation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8ea29778f2114c392619e5f929752c7ab6533352f1e7fa07c4ac09e1159fafa8`
- **Lean 4.36.0 Module:** [`FactMppiLogCuration.lean`](./FactMppiLogCuration.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies FACT gradient-alignment MPPI curation: fixed-weight failure retention fraction N_b/(N_b+N_g+W*n) (prop:add), 67%-faulty NeuroBEM crash reduction from 99% to 3.1% (vs 97-98% robust fit / 71-95% adding crash), +9.3pp look-alike gain, and 3,240 thrust-gain dives (1.4-1.9% vs 7.2-11.1%).

- Verified 3 exact-Q robot-curation suites confirming fixed-weight retention positive remainder, 959-permille crash drop, and uniform 3,240-dive superiority
- Formalized 20 Init-only Lean 4.36.0 theorems including majority_threshold_exceeded, weighted_fault_denominator_grows, and fact_beats_reweighting_uniformly (ALL_ZERO_BAD)
