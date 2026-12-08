# Research Pack: arXiv:2612.10925 (`QuasiperiodicGravityCapillaryWaves`)

- **Paper:** `arXiv:2612.10925` (`math.AP`)
- **Title:** Spatially quasiperiodic gravity--capillary travelling waves in infinite depth
- **Authors:** Bing He, Huasong Xiao, Junfei Cao
- **Sweep / Cycle:** `SW=19947` / `Cycle #1940` / `OPP-2026-12-08-19977`

## Summary of Exact-Q & Constructive Lean Content
We formalize the Diophantine frequency-lattice, analytic amplitude radius, and Schur-complement perturbation bounds establishing spatially quasiperiodic gravity--capillary Euler waves in infinite depth: the irrational Fourier--Bohr frequency lattice $\mathbb{Z} + \mathbb{Z}\sqrt{2}$ governed by the Pell norm lower bound $|m^2 - 2 n^2| \ge 1$ for $(m, n) \neq (0, 0)$ (zero small-divisor collapse), the constructive conformal amplitudes $A = \frac{1}{800}$, $B = \frac{9}{10000}$ strictly inside the dyadic radius $2^{-54}$, and the exact Schur-complement defect inequality $\|M - M_{\mathrm{u}}\| \le 2 \|\Xi\| \|L\| + \|\Xi\|^2 \|\mathcal{A}\| + \|D_{\mathrm{f}}^{-1}\| \|L_{\mathrm{f}}\|^2$ in pure-stdlib `Fraction` Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_quasiperiodic_gravity_capillary_waves.py` — Pure-stdlib zero-float exact rational verifier.
- `lean/QuasiperiodicGravityCapillaryWaves.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.
