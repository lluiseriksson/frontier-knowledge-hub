# Sweep #27283 — Relativistic Spin--Orbit Dynamics of Highly Oblique Exoplanetary Systems I: Cassini Equilibria and Separatrix-Mediated Transitions (`arXiv:2612.09189`, Cycle #3047)

- **Date:** 2026-12-10
- **Paper:** *Relativistic Spin--Orbit Dynamics of Highly Oblique Exoplanetary Systems I: Cassini Equilibria and Separatrix-Mediated Transitions*, `arXiv:2612.09189` (`Astrophysics & General Relativity (astro-ph.EP; gr-qc)`)
- **Contribution:** [#24562 — `contributions/2026-12-10_spin_orbit_cassini/NOTE.md`](../contributions/2026-12-10_spin_orbit_cassini/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27188` | **Verifier SHA-256:** `d93f07d5f0e4758ae2b17c6a9f0f8a5c8fb227a0df79101696f35ecd6b39b505`
- **Verification:** **CLEAN PASS** — `python -W error verify_spin_orbit_cassini.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SpinOrbitCassini.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q dynamical suites covering cubic Hermite smoothstep identities, 3D cross-product spin conservation, and relativistic Cassini bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including cross_orthog_left, cross_orthog_right, and lam_path_bounds (ALL_ZERO_BAD)
