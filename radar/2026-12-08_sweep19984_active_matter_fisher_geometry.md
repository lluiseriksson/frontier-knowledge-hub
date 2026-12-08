# Sweep #19984 — Fisher Information Geometry and Scaling of Nonequilibrium Phase Transitions in Active Matter (`arXiv:2612.11271`, Cycle #1977)

- **Date:** 2026-12-08
- **Paper:** *Fisher Information Geometry and Scaling of Nonequilibrium Phase Transitions in Active Matter*, `arXiv:2612.11271` (`Statistical Mechanics & Active Matter Geometry (cond-mat.stat-mech)`)
- **Contribution:** [#18488 — `contributions/2026-12-08_active_matter_fisher_geometry/NOTE.md`](../contributions/2026-12-08_active_matter_fisher_geometry/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20014` | **Verifier SHA-256:** `901fb666468011f30e5c8eaf2215ba4a4d3e55c76525a0b2dbd28607dc572a18`
- **Verification:** **CLEAN PASS** — `python -W error verify_active_matter_fisher_geometry.py` -> `CHECKS=116`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ActiveMatterFisherGeometry.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 116 exact-Q discrete score covariance SPD minors, replica additivity, and quadratic mixing Fisher envelopes <= N^2 (phi')^2 / 4
- Formalized 20 Init-only Lean 4.36.0 theorems including fisherEntry_cauchy_det_nonneg, mixFisherScaled_symm_weight, and critical_scaling_double_agents (ALL_ZERO_BAD)
