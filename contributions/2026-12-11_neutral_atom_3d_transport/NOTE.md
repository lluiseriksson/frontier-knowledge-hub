# Three-dimensional coherent transport of neutral-atom qubit arrays (`arXiv:2612.17313`)

- **Cycle:** `#3476` | **Contrib:** `#27231` | **Sweep:** `#30382`
- **Opportunity ID:** `OPP-2026-12-11-30287`
- **Domain:** `Quantum Physics (quant-ph); Atomic Physics (physics.atom-ph)`
- **Python Verifier (`-W error`):** [`verify_neutral_atom_3d_transport.py`](./verify_neutral_atom_3d_transport.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0a2b5f9e312fb7dee6cd56ba1f0af2266b86d8abea0bc5c715ff1e0a550e32d3`
- **Lean 4.36.0 Module:** [`NeutralAtom3dTransport.lean`](./NeutralAtom3dTransport.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 44x hologram target-phase error reduction & 87Rb 98.5% (197/200) axial echo contrast across 30 um, 88Sr interlayer block permutation >99.8% atom retention (>99% over 10 hops) & >95% layer-selective fidelity, and 3D array capacity scaling.

- Verified 3 exact-Q neutral-atom suites confirming 44x phase-error drop, 99.8% 10-hop survival chain, and volumetric 3D vs planar array capacity
- Formalized 20 Init-only Lean 4.36.0 theorems including phase_error_44x_reduction, volume_3d_exceeds_planar, and optical_tweezer_3d_distance_sq_nonneg (ALL_ZERO_BAD)
