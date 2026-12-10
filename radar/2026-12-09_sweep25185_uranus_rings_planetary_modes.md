# Sweep #25185 — Searching for planetary normal modes in the rings of Uranus (`arXiv:2612.10011`, Cycle #2729)

- **Date:** 2026-12-09
- **Paper:** *Searching for planetary normal modes in the rings of Uranus*, `arXiv:2612.10011` (`Earth & Planetary Astrophysics, Ring Lindblad Resonances & Planetary Modes (astro-ph.EP)`)
- **Contribution:** [#22749 — `contributions/2026-12-09_uranus_rings_planetary_modes/NOTE.md`](../contributions/2026-12-09_uranus_rings_planetary_modes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25090` | **Verifier SHA-256:** `9fbb5c3f2e6b389753673a37fe90966f07280aa8c02afad81abcedeba1b86515`
- **Verification:** **CLEAN PASS** — `python -W error verify_uranus_rings_modes.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true UranusRingsPlanetaryModes.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 6 epicyclic splittings, 6 Lindblad pattern frequencies m=1..6, and exact rational RMSD^2 = 9/4
- Formalized 20 Init-only Lean 4.36.0 theorems including epicyclic_splitting_identity, n2_gt_k2_of_j2_pos_j4_neg, and rmsdSum2_scale (ALL_ZERO_BAD)
