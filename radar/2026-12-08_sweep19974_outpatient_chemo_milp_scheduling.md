# Sweep #19974 — General model and batch scheduling approach for inter- and intraday scheduling of outpatient chemotherapy appointments (`arXiv:2612.11068`, Cycle #1967)

- **Date:** 2026-12-08
- **Paper:** *General model and batch scheduling approach for inter- and intraday scheduling of outpatient chemotherapy appointments*, `arXiv:2612.11068` (`Optimization, Control & Healthcare MILP Scheduling (math.OC)`)
- **Contribution:** [#18478 — `contributions/2026-12-08_outpatient_chemo_milp_scheduling/NOTE.md`](../contributions/2026-12-08_outpatient_chemo_milp_scheduling/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20004` | **Verifier SHA-256:** `990c703dc68813098ec6a4c5338bacb40623c817595d260b51df67e80c750a27`
- **Verification:** **CLEAN PASS** — `python -W error verify_outpatient_chemo_milp_scheduling.py` -> `CHECKS=41`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true OutpatientChemoMilpScheduling.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 41 exact-Q big-M precedence decouplings, active binary linking windows, span horizons, and nurse-capacity overload slacks
- Formalized 20 Init-only Lean 4.36.0 theorems including bigMSlack_both_active, bigMSlack_nonneg, and nurseExcess2_monotone_cap (ALL_ZERO_BAD)
