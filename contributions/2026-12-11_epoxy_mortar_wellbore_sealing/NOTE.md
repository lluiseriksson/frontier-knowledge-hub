# Geomechanical Behavior of Low-Modulus Epoxy Mortar for Wellbore Sealing: Extreme Plastic Flow and Constitutive Modeling (`arXiv:2612.17130`)

- **Cycle:** `#3596` | **Contrib:** `#27711` | **Sweep:** `#30947`
- **Opportunity ID:** `OPP-2026-12-11-30407`
- **Domain:** `Geophysics (physics.geo-ph); Materials Science (cond-mat.mtrl-sci)`
- **Python Verifier (`-W error`):** [`verify_epoxy_mortar_wellbore_sealing.py`](./verify_epoxy_mortar_wellbore_sealing.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c90d5bb911e0d546fd3dbdf47736d22489df2cf371ca14a59b8f5a5d9e95acb4`
- **Lean 4.36.0 Module:** [`EpoxyMortarWellboreSealing.lean`](./EpoxyMortarWellboreSealing.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies extreme plastic-flow epoxy mortar triaxial sealing mechanics (0-30 MPa confining pressure, 30% axial strain, 49.40 MPa peak deviatoric stress): porosity compaction 1139/10000 -> 196/10000 (>5x drop), throat-area reduction 695/1000 (>2/3), and cleared Mohr-Coulomb peak envelope (eq:model_qpeak, eq:model_backbone).

- Verified 3 exact-Q geomechanical constitutive suites confirming 196/1139 < 1/5 porosity drop, 695/1000 throat constriction, Mohr-Coulomb linear confinement slope, and coordination bounds [95/100, 96/100]
- Formalized 20 Init-only Lean 4.36.0 theorems including porosity_compaction_over_five_x, mohr_coulomb_cleared_linear, and triaxial_mean_stress (ALL_ZERO_BAD)
