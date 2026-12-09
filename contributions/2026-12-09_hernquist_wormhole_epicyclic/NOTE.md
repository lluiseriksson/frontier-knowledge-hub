# Epicyclic Dynamics and Stability of Particle Motion in Wormhole Spacetime (`arXiv:2612.10855`)

- **Cycle:** `#2388` | **Contrib:** `#20124` | **Sweep:** `#22175`
- **Opportunity ID:** `OPP-2026-12-09-22205`
- **Domain:** `Hernquist Dark-Matter Wormhole Epicyclic Stability (gr-qc)`
- **Python Verifier (`-W error`):** [`verify_hernquist_wormhole_epicyclic.py`](./verify_hernquist_wormhole_epicyclic.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0d3b31ee362e31b8f85426fbf36af56a52691e6f2b9b7b1dd63b48fb9ba6fd02`
- **Lean 4.36.0 Module:** [`lean/HernquistWormholeEpicyclic.lean`](./lean/HernquistWormholeEpicyclic.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Hernquist enclosed-mass identity M(r) = M_inf * r^2/(a+r)^2 < M_inf, exact radial monotonicity, and wormhole flare-out metric.

- Verified 3 exact-Q Hernquist mass integral-vs-closed identity, Poisson gravitational potential, and wormhole flare-out metric checks
- Formalized 20 Init-only Lean 4.36.0 theorems including massGap_expand, enclosedMass_le_asymp, and enclosedMass_ratio_mono (ALL_ZERO_BAD)
