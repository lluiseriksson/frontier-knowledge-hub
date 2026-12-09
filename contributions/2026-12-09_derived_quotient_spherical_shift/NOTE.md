# Spherical sources from derived quotients (`arXiv:2612.10166`)

- **Cycle:** `#2668` | **Contrib:** `#21903` | **Sweep:** `#24234`
- **Opportunity ID:** `OPP-2026-12-09-24139`
- **Domain:** `Algebraic Geometry & Representation Theory, Derived Quotients (math.AG, math.RT)`
- **Python Verifier (`-W error`):** [`verify_derived_quotient_spherical_shift.py`](./verify_derived_quotient_spherical_shift.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1a3cbfdd44d8440e2d4a39694f95fc3e66557595f50a7b73d22402de85d1aaa9`
- **Lean 4.36.0 Module:** [`lean/DerivedQuotientSphericalShift.lean`](./lean/DerivedQuotientSphericalShift.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies L_r = tau_{>=1-r} Q truncation bounds, spherical twist-cotwist shift Tw_H H ~ H Cotw_H[2], and composite cotwist triangles.

- Verified 3 exact-integer L_r truncation, Tw_H/Cotw_H degree shift (+2), and composite Euler characteristic triangle relations
- Formalized 20 Init-only Lean 4.36.0 theorems including trunc_lower_nonpos, twist_cotwist_image_identity, and conservative_kernel_vanishes (ALL_ZERO_BAD)
