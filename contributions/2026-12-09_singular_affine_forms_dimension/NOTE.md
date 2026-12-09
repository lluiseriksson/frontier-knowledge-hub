# Infinitely badly approximable and singular affine forms (`arXiv:2612.10108`)

- **Cycle:** `#2693` | **Contrib:** `#22298` | **Sweep:** `#24704`
- **Opportunity ID:** `OPP-2026-12-09-24609`
- **Domain:** `Dynamical Systems & Diophantine Approximation, Singular Affine Forms (math.DS)`
- **Python Verifier (`-W error`):** [`verify_singular_affine_forms_dimension.py`](./verify_singular_affine_forms_dimension.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=16f07e5694c8251b40a57c8764498fa2f402e3f4006f4820d023120680fdf10f`
- **Lean 4.36.0 Module:** [`lean/SingularAffineFormsDimension.lean`](./lean/SingularAffineFormsDimension.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Hausdorff dimension D = mn - mn/(m+n), dual exponent kappa = 1/m + 1/n, product invariant D*kappa = m+n-1, and torus inf-norm distance.

- Verified 3 exact-Q Hausdorff dimension & dual kappa invariants (D*kappa = m+n-1) and exact torus inf-norm distances ||Aq - b||_{Z^m}
- Formalized 20 Init-only Lean 4.36.0 theorems including dimension_numerator_identity, dimension_nonneg, and dimension_symm (ALL_ZERO_BAD)
