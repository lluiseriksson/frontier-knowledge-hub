# Multiplicative renormalization of the quark-sector Schwinger-Dyson equations (`arXiv:2612.11234`)

- **Cycle:** `#2221` | **Contrib:** `#18887` | **Sweep:** `#20673`
- **Opportunity ID:** `OPP-2026-12-08-20703`
- **Domain:** `Schwinger-Dyson QCD Renormalization & Landau Projector (hep-ph, hep-lat, hep-th)`
- **Python Verifier (`-W error`):** [`verify_qcd_transverse_projector_momentum.py`](./verify_qcd_transverse_projector_momentum.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ccd35cf8b600b0947bc736c999be657505a341dc58f7f88e4c686e29855562a1`
- **Lean 4.36.0 Module:** [`lean/QcdTransverseProjectorMomentum.lean`](./lean/QcdTransverseProjectorMomentum.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies gluon transverse momentum projector orthogonality q . P(v) = 0, longitudinal annihilation, and projector idempotence.

- Verified 3 exact-Q Euclidean 4-momentum projections confirming P^2 = P, q . P(v) = 0, and Pythagorean orthogonal energy decomposition
- Formalized 20 Init-only Lean 4.36.0 theorems including transv_dot_zero, proj_idem_1, and pv1_longitudinal_zero (ALL_ZERO_BAD)
