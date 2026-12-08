# Multiple Periodic Solutions for Variable-Exponent p(t)-Lienard Equations (`arXiv:2612.11617`)

- **Cycle:** `#1764` | **Contrib:** `#17935` | **Sweep:** `#19326`
- **Opportunity ID:** `OPP-2026-12-08-19356`
- **Domain:** `Ordinary Differential Equations & Topological Degree (math.CA, math.DS)`
- **Python Verifier (`-W error`):** [`verify_variable_exponent_lienard_periodic_multiplicity.py`](./verify_variable_exponent_lienard_periodic_multiplicity.py) — `CHECKS=12`, `OVERALL: ALL PASS`, `CERT_SHA256=bc1067788eb9080a41cd6a7c7624c08ab09901530079d2714d753301023e60a4`
- **Lean 4.36.0 Module:** [`lean/VariableExponentLienardPeriodicMultiplicity.lean`](./lean/VariableExponentLienardPeriodicMultiplicity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves existence of at least 2m-1 periodic solutions for attractive singular p(t)-Lienard equations via alternating strict lower-upper barriers and Leray-Schauder continuation.

- Verified alternating barrier ordering 0 < c1 < d1 < ... < cm < dm and rational pi-brackets for oscillating singularities u^{-mu} sin(u) guaranteeing >= 2m-1 periodic solutions
- Checked threshold g(1) = sigma - delta vs forcing min h and three-solution gap separation alpha1 < beta1 < alpha2 < beta2
- Formalized 20 Init-only Lean 4.36.0 theorems for multiplicity monotonicity >= 3, alternating c_i/d_i interval spacing, and singularity ordering (ALL_ZERO_BAD)
