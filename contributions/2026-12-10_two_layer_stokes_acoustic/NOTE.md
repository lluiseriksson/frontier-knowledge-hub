# Acoustic binding and modulational instability in two-layer Stokes waves (`arXiv:2612.09385`)

- **Cycle:** `#2972` | **Contrib:** `#24117` | **Sweep:** `#26763`
- **Opportunity ID:** `OPP-2026-12-10-26668`
- **Domain:** `Analysis of PDEs & Water Waves (math.AP)`
- **Python Verifier (`-W error`):** [`verify_two_layer_stokes.py`](./verify_two_layer_stokes.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=30c8c6a0e51ea4dcc0cd26bc5ed7a338ccfcb27e018d44cd7d481ccdf8542245`
- **Lean 4.36.0 Module:** [`TwoLayerStokesAcoustic.lean`](./TwoLayerStokesAcoustic.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies two-layer Stokes acoustic envelope minimum E_e = k*(1/beta + beta/4) >= k eq:parameters via AM-GM square completion 4*beta*(E_e - k) = k*(beta - 2)^2, carrier subharmonic Omega^2, and flatgap spectral differences eq:flatgap.

- Verified 3 exact-Q suites covering AM-GM acoustic resonance minima at beta=2, spectral threshold Omega^2 >= 0, and linear phase relations
- Formalized 20 Init-only Lean 4.36.0 theorems including acoustic_envelope_am_gm, acoustic_envelope_scaled, and stokes_phase_linear_rel (ALL_ZERO_BAD)
