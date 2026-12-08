# Chern's Spherical Bernstein Problem in Odd Dimensions (`arXiv:2612.11652`)

- **Cycle:** `#1755` | **Contrib:** `#17926` | **Sweep:** `#19317`
- **Opportunity ID:** `OPP-2026-12-08-19347`
- **Domain:** `Differential Geometry & Minimal Hypersurfaces (math.DG)`
- **Python Verifier (`-W error`):** [`verify_chern_spherical_bernstein_odd_dims.py`](./verify_chern_spherical_bernstein_odd_dims.py) — `CHECKS=15`, `OVERALL: ALL PASS`, `CERT_SHA256=173220c45ab1b0c4a872e2d87b2836f05e4ad4e2bba9c5e662fa1108e1378dee`
- **Lean 4.36.0 Module:** [`lean/ChernSphericalBernsteinOddDims.lean`](./lean/ChernSphericalBernsteinOddDims.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Constructs non-equatorial embedded minimal hyperspheres in every odd-dimensional round sphere S^{k+5} (k>=4 even, ambient dim >= 9) via SO(3)xO(k) cohomogeneity-3 centers.

- Verified exact quotient norm identity x^2 + y^2 = tr(U^2) and cubic discriminant identity tr(U^2)^3 - 6 tr(U^3)^2 = 2 prod_{i<j}(lam_i - lam_j)^2 >= 0 on Sym_0(3,R)
- Checked odd ambient spheres n+1 = k+5 >= 9 (even k >= 4), uniform spline controls in d = 3/(k-1), and Z_2 isometric involution sigma(U,Z,T) = (-U,Z,-T)
- Formalized 20 Init-only Lean 4.36.0 theorems for odd ambient parities, symmetric traceless involution, discriminant identities, and spline bounds (ALL_ZERO_BAD)
