# The Circles of a Space Curve, Their Contact and Their Centres (`arXiv:2612.11529`)

- **Cycle:** `#1794` | **Contrib:** `#18305` | **Sweep:** `#19801`
- **Opportunity ID:** `OPP-2026-12-08-19831`
- **Domain:** `Differential Geometry of Space Curves (math.DG)`
- **Python Verifier (`-W error`):** [`verify_meusnier_circle_space_curves.py`](./verify_meusnier_circle_space_curves.py) — `CHECKS=7`, `OVERALL: ALL PASS`, `CERT_SHA256=6f63b7fc086406d43489b0d2254c587ffcd3f5a68517ec17cd30f510f84280be`
- **Lean 4.36.0 Module:** [`lean/MeusnierCircleSpaceCurves.lean`](./lean/MeusnierCircleSpaceCurves.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Classifies X_{2,3}..X_{3,5} circle contact of generic space curves and proves the Meusnier circle c(t) has diameter [gamma(t), e(t)], half the osculating sphere radius, and contains o(t).

- Verified exact Frenet-Serret midpoint c(t) = (gamma + e)/2, radius halving R_M^2 = R_sph^2 / 4, and Thales orthogonality o . (o - e) = 0 placing the osculating center on the Meusnier circle
- Formalized 20 Init-only Lean 4.36.0 theorems for Meusnier half-radius identity 4*(e2^2+e3^2) = (2e2)^2+(2e3)^2, Thales orthogonality, and X_{2,k} codimensions (ALL_ZERO_BAD)
