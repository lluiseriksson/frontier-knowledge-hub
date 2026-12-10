# Relational Surface Operations and Quantum Sewing in the Poisson Sigma Model (`arXiv:2612.09892`)

- **Cycle:** `#2789` | **Contrib:** `#22809` | **Sweep:** `#25245`
- **Opportunity ID:** `OPP-2026-12-09-25150`
- **Domain:** `Mathematical Physics & Poisson Geometry, Poisson Sigma Model Sewing (math-ph, math.SG)`
- **Python Verifier (`-W error`):** [`verify_poisson_sigma_sewing.py`](./verify_poisson_sigma_sewing.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c785a009c63288f42fc9e239e352e3fece0c8c89c9b21818511f59612ae7508c`
- **Lean 4.36.0 Module:** [`lean/PoissonSigmaSewing.lean`](./lean/PoissonSigmaSewing.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies all 27 su(2)* Schouten-Jacobi tensor identities, Koszul vector bracket orthogonality & Jacobi identity, and Q^T Q sewing idempotence (tr=2).

- Verified 3 exact-Q suites covering su(2)* Schouten Jacobi identity (all 27 triples), Koszul Lie-Poisson Jacobi identity, and relational sewing matrix L_2 = Q^T Q
- Formalized 20 Init-only Lean 4.36.0 theorems including baccab_x_identity, jacobiX_su2_vanish, and cross_orthog_left (ALL_ZERO_BAD)
