# Sweep #28308 — An efficient delayed variable-and-constraint generation framework for the sequential competitive facility location problem (`arXiv:2612.08849`, Cycle #3182)

- **Date:** 2026-12-10
- **Paper:** *An efficient delayed variable-and-constraint generation framework for the sequential competitive facility location problem*, `arXiv:2612.08849` (`Optimization and Control (math.OC)`)
- **Contribution:** [#25437 — `contributions/2026-12-10_vcg_sequential_facility/NOTE.md`](../contributions/2026-12-10_vcg_sequential_facility/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28213` | **Verifier SHA-256:** `32643dd28541936823ecd0de256c4ec5b5b9a268c8203352fe782ceeb0dc49e4`
- **Verification:** **CLEAN PASS** — `python -W error verify_vcg_sequential_facility.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true VcgSequentialFacility.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Stackelberg facility suites confirming 2r/11 + 5/154 exact gap, minimax relaxation bracketing, and leader-follower complementarity
- Formalized 20 Init-only Lean 4.36.0 theorems including five_over_154_cleared, master_subproblem_sandwich, and symmetric_r_budget_sum (ALL_ZERO_BAD)
