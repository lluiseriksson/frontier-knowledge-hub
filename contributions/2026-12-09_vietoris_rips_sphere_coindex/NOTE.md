# The First Plateau for the Vietoris--Rips Coindex of Spheres (`arXiv:2612.10355`)

- **Cycle:** `#2606` | **Contrib:** `#21496` | **Sweep:** `#23727`
- **Opportunity ID:** `OPP-2026-12-09-23632`
- **Domain:** `Algebraic Topology & Metric Geometry (math.AT)`
- **Python Verifier (`-W error`):** [`verify_vietoris_rips_sphere_coindex.py`](./verify_vietoris_rips_sphere_coindex.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1ee53fedb4fc9831017fffbb35b36558b1bf7e6463c4476846bbfcd7eb20d9f2`
- **Lean 4.36.0 Module:** [`lean/VietorisRipsSphereCoindex.lean`](./lean/VietorisRipsSphereCoindex.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies regular (m+1)-simplex critical zero-barycenter Gram cancellation, exact third-moment vertex maximum f_P(v_0) = m/(m+1)^2, and GH half-scale bound.

- Verified 3 exact-Q simplex zero-barycenter cancellation (m=1..6), cubic third-moment closed form m/(m+1)^2, and c_{m,n}/2 <= d_GH stability checks
- Formalized 20 Init-only Lean 4.36.0 theorems including simplex_barycenter_zero, third_moment_num_factor, and simplex_chord_sq_ident (ALL_ZERO_BAD)
