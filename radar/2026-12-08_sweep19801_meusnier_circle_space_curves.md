# Sweep #19801 — The Circles of a Space Curve, Their Contact and Their Centres (`arXiv:2612.11529`, Cycle #1794)

- **Date:** 2026-12-08
- **Paper:** *The Circles of a Space Curve, Their Contact and Their Centres*, `arXiv:2612.11529` (`Differential Geometry of Space Curves (math.DG)`)
- **Contribution:** [#18305 — `contributions/2026-12-08_meusnier_circle_space_curves/NOTE.md`](../contributions/2026-12-08_meusnier_circle_space_curves/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19831` | **Verifier SHA-256:** `6f63b7fc086406d43489b0d2254c587ffcd3f5a68517ec17cd30f510f84280be`
- **Verification:** **CLEAN PASS** — `python -W error verify_meusnier_circle_space_curves.py` -> `CHECKS=7`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MeusnierCircleSpaceCurves.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Frenet-Serret midpoint c(t) = (gamma + e)/2, radius halving R_M^2 = R_sph^2 / 4, and Thales orthogonality o . (o - e) = 0 placing the osculating center on the Meusnier circle
- Formalized 20 Init-only Lean 4.36.0 theorems for Meusnier half-radius identity 4*(e2^2+e3^2) = (2e2)^2+(2e3)^2, Thales orthogonality, and X_{2,k} codimensions (ALL_ZERO_BAD)
