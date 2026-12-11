# Sweep #30881 — Reconfiguration of acyclic sets in tournaments (`arXiv:2612.17245`, Cycle #3530)

- **Date:** 2026-12-11
- **Paper:** *Reconfiguration of acyclic sets in tournaments*, `arXiv:2612.17245` (`Combinatorics (math.CO)`)
- **Contribution:** [#27645 — `contributions/2026-12-11_tournament_acyclic_reconfiguration/NOTE.md`](../contributions/2026-12-11_tournament_acyclic_reconfiguration/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30341` | **Verifier SHA-256:** `3f1350c7a015d9bf5d2acb625f87d577efab0759777ac8a463f01f959178ac73`
- **Verification:** **CLEAN PASS** — `python -W error verify_tournament_acyclic_reconfiguration.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TournamentAcyclicReconfiguration.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q tournament-reconfiguration suites confirming 3-cycle characterization, PSPACE gadget doubling, and T_5'/U_5-free tripartition bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including acyclic_plus_fvs_equals_vertices, tripartition_pair_lower_bound, and odd_tournament_twop_plus_one (ALL_ZERO_BAD)
