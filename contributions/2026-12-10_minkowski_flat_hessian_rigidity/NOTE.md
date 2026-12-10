# Rigidity of Minkowski Norms with Flat Hessian Metrics (`arXiv:2612.09426`)

- **Cycle:** `#2962` | **Contrib:** `#24107` | **Sweep:** `#26753`
- **Opportunity ID:** `OPP-2026-12-10-26658`
- **Domain:** `Differential Geometry & Finsler/Hessian Geometry (math.DG)`
- **Python Verifier (`-W error`):** [`verify_minkowski_hessian.py`](./verify_minkowski_hessian.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b532645ef86fb4895745f6092d74123d83e8bf2001ebf8086e62b0ed67e14f5c`
- **Lean 4.36.0 Module:** [`MinkowskiFlatHessianRigidity.lean`](./MinkowskiFlatHessianRigidity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Euler homogeneity identities eq:euler for 2-homogeneous energy E = F^2/2, orthonormal Cartan operator commutation [A_X, A_Y] = 0 lem:modal / eq:cubic, and null-chord cubic form <v, A_v v> = sum lambda_j <v, e_j>^3 eq:null-chord.

- Verified 3 exact-Q suites covering non-Euclidean/quadratic Euler homogeneity, modal Cartan commutation, and null-chord cubic forms
- Formalized 20 Init-only Lean 4.36.0 theorems including euler_deg2_quadratic_3d, modal_commutator_diag_entry, and null_chord_cubic_inner_2d (ALL_ZERO_BAD)
