# Sweep #20560 — When Knowledge Goes Stale: Evaluating and Repairing Externalized Knowledge in GUI Agents under Environment Drift (`arXiv:2612.11614`, Cycle #2108)

- **Date:** 2026-12-08
- **Paper:** *When Knowledge Goes Stale: Evaluating and Repairing Externalized Knowledge in GUI Agents under Environment Drift*, `arXiv:2612.11614` (`GUI Agent External Memory & Environment Drift (cs.AI, cs.CL)`)
- **Contribution:** [#18774 — `contributions/2026-12-08_gui_memory_staleness_utility_drift/NOTE.md`](../contributions/2026-12-08_gui_memory_staleness_utility_drift/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20590` | **Verifier SHA-256:** `ccc8accc1bbbaf69592e99dfe4c658c91174e5788c6acb8a6c6556b9a428e239`
- **Verification:** **CLEAN PASS** — `python -W error verify_gui_memory_staleness_utility_drift.py` -> `CHECKS=7`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GuiMemoryStalenessUtilityDrift.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 7 exact-Q staleness partition fractions and E0->E1 utility drift difference decompositions
- Formalized 20 Init-only Lean 4.36.0 theorems including msr_comp_conservation, memUtil_shift, and util_drift_decomp (ALL_ZERO_BAD)
