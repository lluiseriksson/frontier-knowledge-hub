# Sweep #26251 — The class of tripods is a boundary class for upper domination and upper irredundance (`arXiv:2612.09553`, Cycle #2905)

- **Date:** 2026-12-10
- **Paper:** *The class of tripods is a boundary class for upper domination and upper irredundance*, `arXiv:2612.09553` (`Combinatorics & Graph Theory (math.CO)`)
- **Contribution:** [#23670 — `contributions/2026-12-10_tripod_boundary_upper_irred/NOTE.md`](../contributions/2026-12-10_tripod_boundary_upper_irred/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26156` | **Verifier SHA-256:** `f7d80335251a8eae873c046f4fecd89b74a312a587321972d72ad854a3345b83`
- **Verification:** **CLEAN PASS** — `python -W error verify_tripod_irredundance.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TripodUpperIrredundance.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact subset-enumeration graph suites across K3, P4, C4, C5, tripod T_{1,2,2}, and 11-vertex 4-subdivision P_3^{(4)}
- Formalized 20 Init-only Lean 4.36.0 theorems including dom_irred_chain, subdiv_4j_formula_step, and parity_bound_even (ALL_ZERO_BAD)
