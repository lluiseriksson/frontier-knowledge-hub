# The Energetic Cost of Kinetic Discrimination (`arXiv:2612.11104`)

- **Cycle:** `#2284` | **Contrib:** `#19630` | **Sweep:** `#21626`
- **Opportunity ID:** `OPP-2026-12-09-21656`
- **Domain:** `Non-Equilibrium Biochemical Networks & WAG Proofreading (physics.chem-ph)`
- **Python Verifier (`-W error`):** [`verify_kinetic_discrimination_wag_cost.py`](./verify_kinetic_discrimination_wag_cost.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a773dce44cf8f7b357a178405f53097cd74362e3c6b11535c90ee2e7290f7703`
- **Lean 4.36.0 Module:** [`lean/KineticDiscriminationWagCost.lean`](./lean/KineticDiscriminationWagCost.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies WAG kinetic discrimination error bounds 1/a < (k0 + W)/(a*k0 + W) <= 1 with exact gap (a - 1)*W / (a*(a*k0 + W)) and Kirchhoff 3-node flux balance.

- Verified 3 exact-Q WAG kinetic discrimination networks confirming strict error floor above 1/a and Kirchhoff flux conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including wag_gap_lower, wag_gt_inv_a, and kirch_three_node_conserve (ALL_ZERO_BAD)
