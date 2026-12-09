# Positive Liouville Entropy near the Round Two-Sphere (`arXiv:2612.10547`)

- **Cycle:** `#2544` | **Contrib:** `#21434` | **Sweep:** `#23665`
- **Opportunity ID:** `OPP-2026-12-09-23570`
- **Domain:** `Dynamical Systems, Differential Geometry & Geodesic Liouville Entropy (math.DS, math.DG)`
- **Python Verifier (`-W error`):** [`verify_sphere_liouville_metric.py`](./verify_sphere_liouville_metric.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f8d9d65f0dc55123ee1a5051a0da20e028a767dbfa24aa0b7c3f506aac682a48`
- **Lean 4.36.0 Module:** [`lean/SphereLiouvilleMetric.lean`](./lean/SphereLiouvilleMetric.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies conformal metric-Hamiltonian duality g_a*H_a = g_0*H_0, positive perturbed Gaussian curvature K > 0, and Riemann entropy positivity.

- Verified 3 exact-Q conformal symplectic duality, perturbed S^2 curvature positivity, and Liouville entropy lower bound checks
- Formalized 20 Init-only Lean 4.36.0 theorems including conformal_ham_invariant, fermi_det_nonneg, and entropy_gap_pos (ALL_ZERO_BAD)
