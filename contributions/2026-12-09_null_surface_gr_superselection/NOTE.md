# Reduction and superselection of General Relativity on a null surface with boundary (`arXiv:2612.10036`)

- **Cycle:** `#2722` | **Contrib:** `#22742` | **Sweep:** `#25178`
- **Opportunity ID:** `OPP-2026-12-09-25083`
- **Domain:** `Mathematical Physics & Symplectic Geometry, Null-Surface General Relativity (math-ph, gr-qc, math.SG)`
- **Python Verifier (`-W error`):** [`verify_null_surface_gr.py`](./verify_null_surface_gr.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=aaec71da09c395fa600128c47264027545a2bbb86e8356f7c553c84a40ff9aaa`
- **Lean 4.36.0 Module:** [`lean/NullSurfaceGrSuperselection.lean`](./lean/NullSurfaceGrSuperselection.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 4-sector presymplectic gauge rebalancing, linear boundary charges J_{(X,c)}, and midpoint c=1/2 polarization flux.

- Verified 3 exact-Q suites covering 3 polarization flux values (c=0, 1/2, 1), charge additivity/kernel vanishing, and skew pairing
- Formalized 20 Init-only Lean 4.36.0 theorems including presymp4_gauge_rebalance, chargeVal_additive, and skew2_antisymm (ALL_ZERO_BAD)
