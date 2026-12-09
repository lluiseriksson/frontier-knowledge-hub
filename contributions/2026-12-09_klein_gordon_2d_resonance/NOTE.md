# Resonance, Energy Transfer and Radiation Damping for Cubic Klein-Gordon Equations in 2D (`arXiv:2612.10423`)

- **Cycle:** `#2583` | **Contrib:** `#21473` | **Sweep:** `#23704`
- **Opportunity ID:** `OPP-2026-12-09-23609`
- **Domain:** `Dispersive PDEs, 2D Cubic Klein-Gordon Resonance & Radiation Damping (math.AP)`
- **Python Verifier (`-W error`):** [`verify_klein_gordon_2d_resonance.py`](./verify_klein_gordon_2d_resonance.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ade05f8ae91440bae9c3a2ead5ae40df41e9f6c759168834b396de284fd4a349`
- **Lean 4.36.0 Module:** [`lean/KleinGordon2dResonance.lean`](./lean/KleinGordon2dResonance.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies positive small-data Klein-Gordon Hamiltonian, Fermi Golden Rule 3*omega > m spectral radiation threshold, and Sobolev norm cap.

- Verified 3 exact-Q quadratic/quartic energy positivity, third-harmonic continuum radiation threshold, and Sobolev small-data checks
- Formalized 20 Init-only Lean 4.36.0 theorems including kg_quad_energy_nonneg, bound_state_below_mass, and harmonic_over_threshold (ALL_ZERO_BAD)
