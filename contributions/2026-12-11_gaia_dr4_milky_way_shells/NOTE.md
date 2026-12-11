# Phase-Space Shells from the Milky Way's Last Major Merger (`arXiv:2612.17249`)

- **Cycle:** `#3526` | **Contrib:** `#27641` | **Sweep:** `#30877`
- **Opportunity ID:** `OPP-2026-12-11-30337`
- **Domain:** `Astrophysics of Galaxies (astro-ph.GA)`
- **Python Verifier (`-W error`):** [`verify_gaia_dr4_milky_way_shells.py`](./verify_gaia_dr4_milky_way_shells.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4f54d4c1bf5159335d206f2a80b097a0f9fd14fdbc7cda788b31c58305145815`
- **Lean 4.36.0 Module:** [`GaiaDr4MilkyWayShells.lean`](./GaiaDr4MilkyWayShells.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Gaia DR4 GSE stellar-halo nested apocenter shells at 13 & 23 kpc (out to 50 kpc, ~10 Gyr merger disfavoring < 3 Gyr stripping), orbital turning-point v_r = 0 balance (eq:vr), K=2 shell mixture normalization (eq:prapo), and dynamical friction 22.8/13.3 = 12/7 scaling (eq:df).

- Verified 3 exact-Q galactic-dynamics suites confirming 13/23 kpc GSE shell cuts (-1.6 < [Fe/H] < -0.9), orbital turnaround balance, and dynamical-friction scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including radial_turning_point_zero_vr, mixture_fraction_sum_le_one, and dynamical_friction_ratio_twelve_sevenths (ALL_ZERO_BAD)
