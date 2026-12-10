# Beyond Ideal Paraparticles in Superconducting Circuits (`arXiv:2612.08966`)

- **Cycle:** `#3134` | **Contrib:** `#25024` | **Sweep:** `#27815`
- **Opportunity ID:** `OPP-2026-12-10-27720`
- **Domain:** `Strongly Correlated Electrons / Quantum Physics (cond-mat.str-el; quant-ph)`
- **Python Verifier (`-W error`):** [`verify_paraparticle_circuits.py`](./verify_paraparticle_circuits.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=409220c138ab8d8d1cf20287f3013d9f41975813b3cf7cc88a557bc4dc107228`
- **Lean 4.36.0 Module:** [`ParaparticleCircuits.lean`](./ParaparticleCircuits.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies staggered gauge conjugation symmetry U*H1(t, chi)*U^dagger = -H1(t, -chi) eq:topbottom, spectral trace vanishing at chi=0, and flavor projector idempotency eq:flavor.

- Verified 3 exact-Q superconducting paraparticle suites confirming staggered conjugation polarity flip, traceless chi=0 spectral symmetry, and complete orthogonal flavor projectors
- Formalized 20 Init-only Lean 4.36.0 theorems including staggered_hopping_sign_flip, particle_hole_spectral_trace_zero, and projector_idempotent_scalar (ALL_ZERO_BAD)
