# Sweep #21175 — GeoWeave: Aligned Cross-View Benchmark and Method for 3D City Scene Generation (`arXiv:2612.11123`, Cycle #2278)

- **Date:** 2026-12-08
- **Paper:** *GeoWeave: Aligned Cross-View Benchmark and Method for 3D City Scene Generation*, `arXiv:2612.11123` (`Cross-View 3D City Generation & Operator Preconditioning (cs.CV, cs.MM)`)
- **Contribution:** [#19214 — `contributions/2026-12-08_geoweave_operator_bounds/NOTE.md`](../contributions/2026-12-08_geoweave_operator_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-21205` | **Verifier SHA-256:** `3d9f845a0ab5259438a47728bfef0c7a590752fcdfb55ef093f3e91ae7a60822`
- **Verification:** **CLEAN PASS** — `python -W error verify_geoweave_operator_bounds.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GeoweaveOperatorBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q regularized preconditioner spectral bounds confirming sharp monotonicity in condition parameter h >= 0
- Formalized 20 Init-only Lean 4.36.0 theorems including precTopGap_factored, precNum_le_den, and precCross_anti (ALL_ZERO_BAD)
