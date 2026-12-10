# Symmetry and Rigidity of First Eigenspaces (`arXiv:2612.09604`)

- **Cycle:** `#2886` | **Contrib:** `#23651` | **Sweep:** `#26232`
- **Opportunity ID:** `OPP-2026-12-10-26137`
- **Domain:** `Differential Geometry & Spectral Theory (math.DG)`
- **Python Verifier (`-W error`):** [`verify_eigenspace_rigidity.py`](./verify_eigenspace_rigidity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6f5cf49f6080da951925d1e1cb5da75e40e7f83fd4ba579a2178353b360d3bf0`
- **Lean 4.36.0 Module:** [`FirstEigenspaceRigidity.lean`](./FirstEigenspaceRigidity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Mukherjee weighted Rayleigh variance identity E*sum(e_i*f_i^2) - (sum e_i*f_i)^2 = sum_{i<j} e_i*e_j*(f_i - f_j)^2, conformal tensor equations (2S - tr(S)I)grad u = 0, and mean-centering bounds F(v) >= E(1 - |H|^2).

- Verified 3 exact-Q suites covering weighted Lagrange variance (269/144), shift invariance, conformal 2D/3D shear operators, and first-eigenspace centering bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including lagrange_weighted_var_2, conformal_2d_anisotropic_diag, and weighted_var_shift_invariant (ALL_ZERO_BAD)
