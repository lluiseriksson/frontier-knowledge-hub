# Sweep #20018 — Nonlinear gravitational tails of Minkowski spacetime: mimickers, spacetime formulae, and the curvature origin of second-order black hole tails (`arXiv:2612.11693`, Cycle #2011)

- **Date:** 2026-12-08
- **Paper:** *Nonlinear gravitational tails of Minkowski spacetime: mimickers, spacetime formulae, and the curvature origin of second-order black hole tails*, `arXiv:2612.11693` (`General Relativity & Gravitational Wave Tails (gr-qc)`)
- **Contribution:** [#18522 — `contributions/2026-12-08_minkowski_nonlinear_tails/NOTE.md`](../contributions/2026-12-08_minkowski_nonlinear_tails/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20048` | **Verifier SHA-256:** `6e4159fd8b2035f8629a193c44eaf547dd7d2158612584f36d4ecbcfc41332d1`
- **Verification:** **CLEAN PASS** — `python -W error verify_minkowski_nonlinear_tails.py` -> `CHECKS=56`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MinkowskiNonlinearTails.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 56 exact rational Regge-Wheeler radial operator actions and light-cone null-coordinate tail polynomials in v=t+r, u=t-r
- Formalized 20 Init-only Lean 4.36.0 theorems including multipoleDiff_factor, multipoleDiff_nonneg, and minkInterval_factored (ALL_ZERO_BAD)
