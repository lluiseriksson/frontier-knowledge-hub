# GeoWeave: Aligned Cross-View Benchmark and Method for 3D City Scene Generation (`arXiv:2612.11123`)

- **Cycle:** `#2278` | **Contrib:** `#19214` | **Sweep:** `#21175`
- **Opportunity ID:** `OPP-2026-12-08-21205`
- **Domain:** `Cross-View 3D City Generation & Operator Preconditioning (cs.CV, cs.MM)`
- **Python Verifier (`-W error`):** [`verify_geoweave_operator_bounds.py`](./verify_geoweave_operator_bounds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3d9f845a0ab5259438a47728bfef0c7a590752fcdfb55ef093f3e91ae7a60822`
- **Lean 4.36.0 Module:** [`lean/GeoweaveOperatorBounds.lean`](./lean/GeoweaveOperatorBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies regularized preconditioner rational spectral envelope 1/20 < (h + 20)/(20*(h + 1)) <= 1, gap 19*h, and monotonicity law.

- Verified 3 exact-Q regularized preconditioner spectral bounds confirming sharp monotonicity in condition parameter h >= 0
- Formalized 20 Init-only Lean 4.36.0 theorems including precTopGap_factored, precNum_le_den, and precCross_anti (ALL_ZERO_BAD)
