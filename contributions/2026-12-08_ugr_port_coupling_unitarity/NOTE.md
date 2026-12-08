# Topologically robust unidirectionally guided resonance (`arXiv:2612.11232`)

- **Cycle:** `#2220` | **Contrib:** `#18886` | **Sweep:** `#20672`
- **Opportunity ID:** `OPP-2026-12-08-20702`
- **Domain:** `Unidirectional Guided Resonance Optics & Coupled-Mode Unitarity (physics.optics)`
- **Python Verifier (`-W error`):** [`verify_ugr_port_coupling_unitarity.py`](./verify_ugr_port_coupling_unitarity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5d46586f2e235409a4e086d67d75d860b03c77abe85c2d3399b52576508b5035`
- **Lean 4.36.0 Module:** [`lean/UgrPortCouplingUnitarity.lean`](./lean/UgrPortCouplingUnitarity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies coupled-mode port radiation conservation |d_u|^2 + |d_d|^2 = 2*gamma and exact UGR upward decoupling d_u = 0.

- Verified 3 exact-Q lossless slab scattering points confirming angle/phase-independent total decay rate 2*gamma
- Formalized 20 Init-only Lean 4.36.0 theorems including ports_sum_conserved, unitFactor_unitary, and duRaw_ugr_exact (ALL_ZERO_BAD)
