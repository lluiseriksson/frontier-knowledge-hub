# Conservation laws for stationary harmonic maps into closed manifolds and applications (`arXiv:2612.09906`)

- **Cycle:** `#2782` | **Contrib:** `#22802` | **Sweep:** `#25238`
- **Opportunity ID:** `OPP-2026-12-09-25143`
- **Domain:** `Geometric PDEs & Calculus of Variations, Stationary Harmonic Maps (math.AP, math.DG)`
- **Python Verifier (`-W error`):** [`verify_harmonic_conservation.py`](./verify_harmonic_conservation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=150600664c4a14b09fe63b292933317f0e766d1aab5b7c0684233cd22d600244`
- **Lean 4.36.0 Module:** [`lean/HarmonicMapConservation.lean`](./lean/HarmonicMapConservation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Shatah S^2 current reconstruction sum_a u^a J^{ab} = p^b, discrete curl-grad zero residual on 4x4 grid, and normal multiplier (17/4).

- Verified 3 exact-Q suites covering Shatah S^2 frame reconstruction sum_a u^a J^{ab} = p^b, 4x4 discrete curl-grad cancellation (residual=0), and harmonic tension multiplier 17/4
- Formalized 20 Init-only Lean 4.36.0 theorems including shatahRecon3_exact, shatahRecon3_on_unit_tangent, and jacobianDet2_antisymm_rows (ALL_ZERO_BAD)
