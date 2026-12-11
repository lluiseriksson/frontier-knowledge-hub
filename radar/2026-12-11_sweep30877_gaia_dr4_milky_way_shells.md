# Sweep #30877 — Phase-Space Shells from the Milky Way's Last Major Merger (`arXiv:2612.17249`, Cycle #3526)

- **Date:** 2026-12-11
- **Paper:** *Phase-Space Shells from the Milky Way's Last Major Merger*, `arXiv:2612.17249` (`Astrophysics of Galaxies (astro-ph.GA)`)
- **Contribution:** [#27641 — `contributions/2026-12-11_gaia_dr4_milky_way_shells/NOTE.md`](../contributions/2026-12-11_gaia_dr4_milky_way_shells/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30337` | **Verifier SHA-256:** `4f54d4c1bf5159335d206f2a80b097a0f9fd14fdbc7cda788b31c58305145815`
- **Verification:** **CLEAN PASS** — `python -W error verify_gaia_dr4_milky_way_shells.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GaiaDr4MilkyWayShells.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q galactic-dynamics suites confirming 13/23 kpc GSE shell cuts (-1.6 < [Fe/H] < -0.9), orbital turnaround balance, and dynamical-friction scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including radial_turning_point_zero_vr, mixture_fraction_sum_le_one, and dynamical_friction_ratio_twelve_sevenths (ALL_ZERO_BAD)
