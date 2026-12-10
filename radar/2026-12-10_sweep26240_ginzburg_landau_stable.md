# Sweep #26240 — Stable solutions of the Ginzburg--Landau equation (`arXiv:2612.09577`, Cycle #2894)

- **Date:** 2026-12-10
- **Paper:** *Stable solutions of the Ginzburg--Landau equation*, `arXiv:2612.09577` (`Analysis of Partial Differential Equations (math.AP)`)
- **Contribution:** [#23659 — `contributions/2026-12-10_ginzburg_landau_stable/NOTE.md`](../contributions/2026-12-10_ginzburg_landau_stable/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26145` | **Verifier SHA-256:** `85690288f4b6f33cb2a9d4d4c36a7e5a10bbf719bf858909f3e39fb0cb2c1527`
- **Verification:** **CLEAN PASS** — `python -W error verify_gl_stable_quad.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GinzburgLandauStable.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering eq:rules radial vortex ODE elimination, Frobenius Jacobian norm identity, and shifted 2x2 negative-definite matrix bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including sylvester_neg_def_nonpos, sylvester_quadratic_identity, and jacobian_trace_det_square_identity (ALL_ZERO_BAD)
