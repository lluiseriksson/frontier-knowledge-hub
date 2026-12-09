# Koebe Radius for Typically Real and Complex Univalent Polynomials (`arXiv:2612.10241`)

- **Cycle:** `#2642` | **Contrib:** `#21877` | **Sweep:** `#24208`
- **Opportunity ID:** `OPP-2026-12-09-24113`
- **Domain:** `Complex Variables, Univalent Polynomials & Koebe Radius (math.CV)`
- **Python Verifier (`-W error`):** [`verify_koebe_radius_brandt_polynomial.py`](./verify_koebe_radius_brandt_polynomial.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=28e49c48c5dbdec646ea24b6fb542c7c529a77175a9a649f03d655af6ae62696`
- **Lean 4.36.0 Module:** [`lean/KoebeRadiusBrandtPolynomial.lean`](./lean/KoebeRadiusBrandtPolynomial.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Brandt typically-real Koebe radius chain b_1 = 1 > b_2 = 1/2 > b_4 = 1/3 > 1/4, Chebyshev U_k boundary roots, and Koebe k(-1) = -1/4.

- Verified 3 exact-Q rational Brandt Koebe radii (1, 1/2, 1/3), finite telescoping Koebe series identity, and Chebyshev U_2(1/2) = 0 checks
- Formalized 20 Init-only Lean 4.36.0 theorems including koebe_partial_n1_exact, cheb_u2_scale_homog, and koebe_denom_pos (ALL_ZERO_BAD)
