# On Complete Hypersurfaces in Euclidean Space with Bounded Higher Order Mean Curvature (`arXiv:2612.09168`)

- **Cycle:** `#3055` | **Contrib:** `#24570` | **Sweep:** `#27291`
- **Opportunity ID:** `OPP-2026-12-10-27196`
- **Domain:** `Differential Geometry (math.DG)`
- **Python Verifier (`-W error`):** [`verify_hypersurface_curvature.py`](./verify_hypersurface_curvature.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e07ebc8e4b15317273609eb8dd30f64ec14db5bfd9701b6925de94469865b6c0`
- **Lean 4.36.0 Module:** [`HypersurfaceCurvature.lean`](./HypersurfaceCurvature.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact scalar curvature R >= 0 iff |A|^2 <= n^2*H^2 eq:RMayor0, umbilic Newton-Maclaurin gap |A|^2 - n*H^2 >= 0, and scalar splitting gap (n-1)^2 R >= n(n-2) H^2.

- Verified 3 exact-Q differential-geometry suites over rational principal curvatures confirming |A|^2 + n(n-1)R = n^2 H^2, scalar splitting bounds, and homogeneous dilation scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including two_var_umbilic_identity, three_var_umbilic_identity, and scalar_splitting_gap (ALL_ZERO_BAD)
