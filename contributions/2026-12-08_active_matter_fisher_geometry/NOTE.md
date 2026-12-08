# Fisher Information Geometry and Scaling of Nonequilibrium Phase Transitions in Active Matter (`arXiv:2612.11271`)

- **Cycle:** `#1977` | **Contrib:** `#18488` | **Sweep:** `#19984`
- **Opportunity ID:** `OPP-2026-12-08-20014`
- **Domain:** `Statistical Mechanics & Active Matter Geometry (cond-mat.stat-mech)`
- **Python Verifier (`-W error`):** [`verify_active_matter_fisher_geometry.py`](./verify_active_matter_fisher_geometry.py) — `CHECKS=116`, `OVERALL: ALL PASS`, `CERT_SHA256=901fb666468011f30e5c8eaf2215ba4a4d3e55c76525a0b2dbd28607dc572a18`
- **Lean 4.36.0 Module:** [`lean/ActiveMatterFisherGeometry.lean`](./lean/ActiveMatterFisherGeometry.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Characterizes nonequilibrium phase transitions via positive-semidefinite Fisher metrics G_ij and quadratic mixing scaling G_mix = N^2 [phi'(mu)]^2 w(1-w).

- Verified 116 exact-Q discrete score covariance SPD minors, replica additivity, and quadratic mixing Fisher envelopes <= N^2 (phi')^2 / 4
- Formalized 20 Init-only Lean 4.36.0 theorems including fisherEntry_cauchy_det_nonneg, mixFisherScaled_symm_weight, and critical_scaling_double_agents (ALL_ZERO_BAD)
