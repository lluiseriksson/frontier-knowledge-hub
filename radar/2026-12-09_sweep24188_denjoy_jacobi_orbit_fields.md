# Sweep #24188 — Jacobi fields and Denjoy dynamics on Aubry--Mather sets (`arXiv:2612.10294`, Cycle #2622)

- **Date:** 2026-12-09
- **Paper:** *Jacobi fields and Denjoy dynamics on Aubry--Mather sets*, `arXiv:2612.10294` (`Dynamical Systems, Aubry-Mather Theory (math.DS)`)
- **Contribution:** [#21857 — `contributions/2026-12-09_denjoy_jacobi_orbit_fields/NOTE.md`](../contributions/2026-12-09_denjoy_jacobi_orbit_fields/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24093` | **Verifier SHA-256:** `ecaa4f18309791aea91b2f4d1b0ab480894ae9f03fae1ceaa3a5f779c393932c`
- **Verification:** **CLEAN PASS** — `python -W error verify_denjoy_jacobi_orbit_fields.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DenjoyJacobiOrbitFields.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q symplectic Wronskian conservation (-2/3), twist-map area preservation (det=1), and quadratic secant-slope recurrence checks
- Formalized 20 Init-only Lean 4.36.0 theorems including wronskian_conserved, twist_map_det_one, and jacobi_step_linear_add (ALL_ZERO_BAD)
