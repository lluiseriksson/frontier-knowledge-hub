# Minimizing Polarization and Disagreement in AI-Mediated Communication (`arXiv:2612.08941`)

- **Cycle:** `#3142` | **Contrib:** `#25032` | **Sweep:** `#27823`
- **Opportunity ID:** `OPP-2026-12-10-27728`
- **Domain:** `Social and Information Networks / AI / Computers and Society (cs.SI; cs.AI; cs.CY)`
- **Python Verifier (`-W error`):** [`verify_fj_mediation_polarization.py`](./verify_fj_mediation_polarization.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0858ae8530daecafa8718e794195e5e3cf16b83f81cd33479bb3f12d1a4c1b7a`
- **Lean 4.36.0 Module:** [`FjMediationPolarization.lean`](./FjMediationPolarization.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Friedkin-Johnsen polarization mean-variance decomposition eq:polarization-decomposition, exact rational non-supermodularity witness -74295/12142592, and clamped alpha-Lipschitz bounds.

- Verified 3 exact-Q FJ mediation suites confirming pi(z) variance decomposition, exact 3-node non-supermodular PD gap -74295/12142592, and [-1,1]-clamped Lipschitz continuity
- Formalized 20 Init-only Lean 4.36.0 theorems including polarization_decomp_two, disagreement_edge_sym, and non_supermodular_gap_witness (ALL_ZERO_BAD)
