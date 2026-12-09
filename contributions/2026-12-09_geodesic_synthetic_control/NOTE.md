# Geodesic Synthetic Control: Augmentation and Difference-in-Differences (`arXiv:2612.10472`)

- **Cycle:** `#2562` | **Contrib:** `#21452` | **Sweep:** `#23683`
- **Opportunity ID:** `OPP-2026-12-09-23588`
- **Domain:** `Causal Inference, Riemannian Geodesic Synthetic Control & Wasserstein Transport (stat.ME)`
- **Python Verifier (`-W error`):** [`verify_geodesic_synthetic_control.py`](./verify_geodesic_synthetic_control.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=664f84a59751ca9e1abbe8b158de0e52c4af43e234a6de6a8158e128cebd07ab`
- **Lean 4.36.0 Module:** [`lean/GeodesicSyntheticControl.lean`](./lean/GeodesicSyntheticControl.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies geodesic arc-length additivity d(gamma(r),gamma(s)) = |r-s|d(a,b), barycentric simplex weights, and log-transport group composition.

- Verified 3 exact-Q geodesic segment additivity, simplex Frechet weights, and abelian parallel transport composition checks
- Formalized 20 Init-only Lean 4.36.0 theorems including geodesic_segment_additive, transport_composition, and transport_inverse (ALL_ZERO_BAD)
