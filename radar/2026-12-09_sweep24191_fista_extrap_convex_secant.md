# Sweep #24191 — FISTA converges only weakly (`arXiv:2612.10287`, Cycle #2625)

- **Date:** 2026-12-09
- **Paper:** *FISTA converges only weakly*, `arXiv:2612.10287` (`Optimization and Control, FISTA Convergence (math.OC)`)
- **Contribution:** [#21860 — `contributions/2026-12-09_fista_extrap_convex_secant/NOTE.md`](../contributions/2026-12-09_fista_extrap_convex_secant/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24096` | **Verifier SHA-256:** `5c027ca0e535f42754f7f8c88a48966e17d5b6f2dc6727537f9ed335357c9fc5`
- **Verification:** **CLEAN PASS** — `python -W error verify_fista_extrap_convex_secant.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FistaExtrapConvexSecant.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q convex extrapolation, FISTA step contraction (5/6 <= 5/4), and Jensen convex combination checks
- Formalized 20 Init-only Lean 4.36.0 theorems including extrap_from_jensen, extrap_implies_jensen, and fista_rho_attenuation (ALL_ZERO_BAD)
