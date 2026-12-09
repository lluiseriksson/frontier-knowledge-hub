# Sweep #21626 — The Energetic Cost of Kinetic Discrimination (`arXiv:2612.11104`, Cycle #2284)

- **Date:** 2026-12-09
- **Paper:** *The Energetic Cost of Kinetic Discrimination*, `arXiv:2612.11104` (`Non-Equilibrium Biochemical Networks & WAG Proofreading (physics.chem-ph)`)
- **Contribution:** [#19630 — `contributions/2026-12-09_kinetic_discrimination_wag_cost/NOTE.md`](../contributions/2026-12-09_kinetic_discrimination_wag_cost/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-21656` | **Verifier SHA-256:** `a773dce44cf8f7b357a178405f53097cd74362e3c6b11535c90ee2e7290f7703`
- **Verification:** **CLEAN PASS** — `python -W error verify_kinetic_discrimination_wag_cost.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true KineticDiscriminationWagCost.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q WAG kinetic discrimination networks confirming strict error floor above 1/a and Kirchhoff flux conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including wag_gap_lower, wag_gt_inv_a, and kirch_three_node_conserve (ALL_ZERO_BAD)
