# When Knowledge Goes Stale: Evaluating and Repairing Externalized Knowledge in GUI Agents under Environment Drift (`arXiv:2612.11614`)

- **Cycle:** `#2108` | **Contrib:** `#18774` | **Sweep:** `#20560`
- **Opportunity ID:** `OPP-2026-12-08-20590`
- **Domain:** `GUI Agent External Memory & Environment Drift (cs.AI, cs.CL)`
- **Python Verifier (`-W error`):** [`verify_gui_memory_staleness_utility_drift.py`](./verify_gui_memory_staleness_utility_drift.py) — `CHECKS=7`, `OVERALL: ALL PASS`, `CERT_SHA256=ccc8accc1bbbaf69592e99dfe4c658c91174e5788c6acb8a6c6556b9a428e239`
- **Lean 4.36.0 Module:** [`lean/GuiMemoryStalenessUtilityDrift.lean`](./lean/GuiMemoryStalenessUtilityDrift.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies memory staleness rate MSR in [0, 1] conservation and exact environment-drift memory utility difference decomposition.

- Verified 7 exact-Q staleness partition fractions and E0->E1 utility drift difference decompositions
- Formalized 20 Init-only Lean 4.36.0 theorems including msr_comp_conservation, memUtil_shift, and util_drift_decomp (ALL_ZERO_BAD)
