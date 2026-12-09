# Sweep #23188 — Unfolding complex time onto a Riemann surface to infer the fate of nonlinear dynamics (`arXiv:2612.10630`, Cycle #2512)

- **Date:** 2026-12-09
- **Paper:** *Unfolding complex time onto a Riemann surface to infer the fate of nonlinear dynamics*, `arXiv:2612.10630` (`Nonlinear Dynamical Systems, Riemann Time Compactification & Pade Approximants (eess.SY)`)
- **Contribution:** [#21017 — `contributions/2026-12-09_riemann_time_pade_dynamical/NOTE.md`](../contributions/2026-12-09_riemann_time_pade_dynamical/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22714` | **Verifier SHA-256:** `0d224d6847ba893b16646f109e92e80de6f24a8b849de17fbcee9dd72c0f12d8`
- **Verification:** **CLEAN PASS** — `python -W error verify_riemann_time_pade_dynamical.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RiemannTimePadeDynamical.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q time-compactification bijection, negative Lyapunov escape indicator monotonicity, and diagonal Pade rational residual checks
- Formalized 20 Init-only Lean 4.36.0 theorems including pade_geom_residual_id, time_ratio_sq_le_one, and quad_indicator_even_dx (ALL_ZERO_BAD)
