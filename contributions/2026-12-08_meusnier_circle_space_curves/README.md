# The Circles of a Space Curve, Their Contact and Their Centres (`arXiv:2612.11529`)

Pure-stdlib exact Frenet–Serret rational geometry verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of Meusnier circles and osculating spheres (arXiv:2612.11529):

- Exact midpoint identity $c(t) = \frac{1}{2}(\gamma(t) + e(t))$, radius halving $R_M^2 = R_{\mathrm{sph}}^2 / 4$, and Thales-orthogonality showing the osculating circle centre lies on the Meusnier circle.
- Generic singularity contact codimensions $X_{2,3}, X_{2,4}, X_{2,5}$.

## Files
- `verify_meusnier_circle_space_curves.py` — pure-stdlib zero-float Frenet–Serret circle verifier.
- `lean/MeusnierCircleSpaceCurves.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
