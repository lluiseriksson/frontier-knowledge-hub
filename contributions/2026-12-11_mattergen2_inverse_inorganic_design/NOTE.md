# MatterGen2: Inverse design of inorganic materials with up to 100 atoms (`arXiv:2612.17224`)

- **Cycle:** `#3550` | **Contrib:** `#27665` | **Sweep:** `#30901`
- **Opportunity ID:** `OPP-2026-12-11-30361`
- **Domain:** `Materials Science (cond-mat.mtrl-sci); Artificial Intelligence (cs.AI); Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_mattergen2_inverse_inorganic_design.py`](./verify_mattergen2_inverse_inorganic_design.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3e0e579c92ca7bf3f97bc4b76230997dfa15920fe064de3837c62fa7acb8f0ac`
- **Lean 4.36.0 Module:** [`MatterGen2InverseDesign.lean`](./MatterGen2InverseDesign.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies MatterGen2 crystal diffusion design constraints (eq:mg2-step-budget, eq:mg2-batch-limits, eq:dielectric-ft-thresholds, eq:dielectric-ft-replay): N_max <= 100 step schedule K in {250, 500, 750}, joint dielectric threshold E_g >= 3 eV, kappa >= 30 & E_g * kappa >= 210 eV, and 260 inverse targets.

- Verified 3 exact-Q materials-diffusion suites confirming step/batch constraints, strict joint dielectric filtering, and smoothed importance weights
- Formalized 20 Init-only Lean 4.36.0 theorems including batch_limit_n100_b150, dielectric_box_strictly_weaker_than_prod, and element_corruption_weights_unity (ALL_ZERO_BAD)
