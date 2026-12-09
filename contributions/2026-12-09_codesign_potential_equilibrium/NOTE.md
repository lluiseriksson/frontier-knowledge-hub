# Towards a theory of strategic interactions in monotone co-design problems (`arXiv:2612.10738`)

- **Cycle:** `#2450` | **Contrib:** `#20576` | **Sweep:** `#22682`
- **Opportunity ID:** `OPP-2026-12-09-22272`
- **Domain:** `Monotone Co-Design Games & Strategic Potential Equilibria (cs.GT, math.CT)`
- **Python Verifier (`-W error`):** [`verify_codesign_potential_equilibrium.py`](./verify_codesign_potential_equilibrium.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c48ac66cbf891a82d9559e0eb8c5dd591cbce278c9713826a406067ee7d8f004`
- **Lean 4.36.0 Module:** [`lean/CodesignPotentialEquilibrium.lean`](./lean/CodesignPotentialEquilibrium.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies potential maximizer Nash equilibrium equivalence, series co-design margin conservation, and monotone lattice join/meet bounds.

- Verified 3 exact-Q potential equilibrium alignment, co-design interconnection feasibility, and principal DP join dominance checks
- Formalized 20 Init-only Lean 4.36.0 theorems including cardinal_potential_max_eq, feasible_series_margin, and dp_join_assoc (ALL_ZERO_BAD)
