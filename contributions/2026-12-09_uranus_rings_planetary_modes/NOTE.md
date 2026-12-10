# Searching for planetary normal modes in the rings of Uranus (`arXiv:2612.10011`)

- **Cycle:** `#2729` | **Contrib:** `#22749` | **Sweep:** `#25185`
- **Opportunity ID:** `OPP-2026-12-09-25090`
- **Domain:** `Earth & Planetary Astrophysics, Ring Lindblad Resonances & Planetary Modes (astro-ph.EP)`
- **Python Verifier (`-W error`):** [`verify_uranus_rings_modes.py`](./verify_uranus_rings_modes.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9fbb5c3f2e6b389753673a37fe90966f07280aa8c02afad81abcedeba1b86515`
- **Lean 4.36.0 Module:** [`lean/UranusRingsPlanetaryModes.lean`](./lean/UranusRingsPlanetaryModes.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies J2/J4 epicyclic splitting n^2 - kappa^2 = mu*(3*J2*r^2 - 15/2*J4*r^4), Lindblad pattern speeds, and nonnegative RMSD^2.

- Verified 3 exact-Q suites covering 6 epicyclic splittings, 6 Lindblad pattern frequencies m=1..6, and exact rational RMSD^2 = 9/4
- Formalized 20 Init-only Lean 4.36.0 theorems including epicyclic_splitting_identity, n2_gt_k2_of_j2_pos_j4_neg, and rmsdSum2_scale (ALL_ZERO_BAD)
