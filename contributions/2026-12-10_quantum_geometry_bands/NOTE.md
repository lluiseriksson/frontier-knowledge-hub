# From Two-Band Topology to Single-Band Quantum Geometry (`arXiv:2612.09304`)

- **Cycle:** `#3012` | **Contrib:** `#24527` | **Sweep:** `#27248`
- **Opportunity ID:** `OPP-2026-12-10-27153`
- **Domain:** `Condensed Matter & Quantum Geometry (cond-mat.mes-hall)`
- **Python Verifier (`-W error`):** [`verify_quantum_geometry.py`](./verify_quantum_geometry.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b43ebfa906c71fc6dc63555e01460623b72e60ac5e62631640487a59ff8559f9`
- **Lean 4.36.0 Module:** [`QuantumGeometryBands.lean`](./QuantumGeometryBands.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies non-Abelian QGT complex Cauchy-Schwarz det(g) >= omega^2 (BJ bound) eq:nonAbelian-QGT, AM-GM metric trace bound Tr(g)^2 >= 4*det(g) >= 4*omega^2 (CM bound), and particle-hole symmetric band metric equality g^11 == g^22 eq:chiral-equality.

- Verified 3 exact-Q suites covering 2-band complex QGT Berry-metric bounds, AM-GM trace bounds, and chiral two-band Dirac metric equality
- Formalized 20 Init-only Lean 4.36.0 theorems including complex_one_mode_qgt_id, amgm_metric_trace, and bj_implies_cm_sq (ALL_ZERO_BAD)
