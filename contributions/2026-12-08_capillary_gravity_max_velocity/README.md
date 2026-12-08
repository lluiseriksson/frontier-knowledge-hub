# Research Pack: arXiv:2612.11082 (`CapillaryGravityMaxVelocity`)

- **Paper:** `arXiv:2612.11082` (`math.AP`)
- **Title:** On the location of the maximum horizontal velocity in irrotational capillary-gravity waves
- **Authors:** Yong Zhang, Yan Bai
- **Sweep / Cycle:** `SW=19925` / `Cycle #1918` / `OPP-2026-12-08-19955`

## Summary of Exact-Q & Constructive Lean Content
We formalize exact rational identities at the distinguished bifurcation threshold $d_* = \frac{1}{2}\ln 3$, where $e^{2 n d_*} = 3^n$ renders all hyperbolic dispersion coefficients $\sinh^2(n d_*) = \frac{(3^n - 1)^2}{4 \cdot 3^n}$, $\cosh^2(n d_*) = \frac{(3^n + 1)^2}{4 \cdot 3^n}$, and $\mu_n = n \coth(n d_*) = n \frac{3^n + 1}{3^n - 1}$ strictly rational ($\sinh^2(d_*) = \frac{1}{3}$, $\mu_1 = 2$, $\sinh^2(2 d_*) = \frac{16}{9}$, $\mu_2 = \frac{5}{2}$), together with the capillary-gravity critical parameter relations $\lambda_* = \frac{6}{11} g$, $\sigma = \frac{1}{11} g$, $Q_* = \lambda_* + 2 g d_*$, $\frac{1}{2} C_1(F_{ww}[\phi,\phi]) = 3 g b$, $\frac{1}{2} C_2(F_{ww}[\phi,\phi]) = \frac{3}{2} g$, and the bifurcation slope ratio $r^2 = \frac{8 + 6 d}{20 + 9 d} \in (0, 1)$ in `Init`-only Lean 4.36.0 (`20` theorems) and pure-stdlib exact `Fraction` Python (`verify_capillary_gravity_max_velocity.py`).

## Files
- `verify_capillary_gravity_max_velocity.py` — Pure-stdlib zero-float exact rational verifier.
- `lean/CapillaryGravityMaxVelocity.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.
