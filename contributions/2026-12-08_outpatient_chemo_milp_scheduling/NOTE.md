# General model and batch scheduling approach for inter- and intraday scheduling of outpatient chemotherapy appointments (`arXiv:2612.11068`)

- **Cycle:** `#1967` | **Contrib:** `#18478` | **Sweep:** `#19974`
- **Opportunity ID:** `OPP-2026-12-08-20004`
- **Domain:** `Optimization, Control & Healthcare MILP Scheduling (math.OC)`
- **Python Verifier (`-W error`):** [`verify_outpatient_chemo_milp_scheduling.py`](./verify_outpatient_chemo_milp_scheduling.py) — `CHECKS=41`, `OVERALL: ALL PASS`, `CERT_SHA256=990c703dc68813098ec6a4c5338bacb40623c817595d260b51df67e80c750a27`
- **Lean 4.36.0 Module:** [`lean/OutpatientChemoMilpScheduling.lean`](./lean/OutpatientChemoMilpScheduling.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Formulates integrated inter-/intraday chemotherapy MILP with big-M cycle precedence windows, linked job series, and nurse-block overload bounds.

- Verified 41 exact-Q big-M precedence decouplings, active binary linking windows, span horizons, and nurse-capacity overload slacks
- Formalized 20 Init-only Lean 4.36.0 theorems including bigMSlack_both_active, bigMSlack_nonneg, and nurseExcess2_monotone_cap (ALL_ZERO_BAD)
