# FISTA converges only weakly (`arXiv:2612.10287`)

- **Cycle:** `#2625` | **Contrib:** `#21860` | **Sweep:** `#24191`
- **Opportunity ID:** `OPP-2026-12-09-24096`
- **Domain:** `Optimization and Control, FISTA Convergence (math.OC)`
- **Python Verifier (`-W error`):** [`verify_fista_extrap_convex_secant.py`](./verify_fista_extrap_convex_secant.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5c027ca0e535f42754f7f8c88a48966e17d5b6f2dc6727537f9ed335357c9fc5`
- **Lean 4.36.0 Module:** [`lean/FistaExtrapConvexSecant.lean`](./lean/FistaExtrapConvexSecant.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies convex extrapolation inequality phi(x + alpha(x-x_-)) >= phi(x) + alpha(phi(x)-phi(x_-)), quadratic excess a*alpha*(1+alpha)*(x-x_-)^2, and step contraction.

- Verified 3 exact-Q convex extrapolation, FISTA step contraction (5/6 <= 5/4), and Jensen convex combination checks
- Formalized 20 Init-only Lean 4.36.0 theorems including extrap_from_jensen, extrap_implies_jensen, and fista_rho_attenuation (ALL_ZERO_BAD)
