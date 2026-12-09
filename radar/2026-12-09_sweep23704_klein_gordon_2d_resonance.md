# Sweep #23704 — Resonance, Energy Transfer and Radiation Damping for Cubic Klein-Gordon Equations in 2D (`arXiv:2612.10423`, Cycle #2583)

- **Date:** 2026-12-09
- **Paper:** *Resonance, Energy Transfer and Radiation Damping for Cubic Klein-Gordon Equations in 2D*, `arXiv:2612.10423` (`Dispersive PDEs, 2D Cubic Klein-Gordon Resonance & Radiation Damping (math.AP)`)
- **Contribution:** [#21473 — `contributions/2026-12-09_klein_gordon_2d_resonance/NOTE.md`](../contributions/2026-12-09_klein_gordon_2d_resonance/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23609` | **Verifier SHA-256:** `ade05f8ae91440bae9c3a2ead5ae40df41e9f6c759168834b396de284fd4a349`
- **Verification:** **CLEAN PASS** — `python -W error verify_klein_gordon_2d_resonance.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true KleinGordon2dResonance.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q quadratic/quartic energy positivity, third-harmonic continuum radiation threshold, and Sobolev small-data checks
- Formalized 20 Init-only Lean 4.36.0 theorems including kg_quad_energy_nonneg, bound_state_below_mass, and harmonic_over_threshold (ALL_ZERO_BAD)
