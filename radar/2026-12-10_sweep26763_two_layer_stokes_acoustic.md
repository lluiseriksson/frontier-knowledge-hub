# Sweep #26763 — Acoustic binding and modulational instability in two-layer Stokes waves (`arXiv:2612.09385`, Cycle #2972)

- **Date:** 2026-12-10
- **Paper:** *Acoustic binding and modulational instability in two-layer Stokes waves*, `arXiv:2612.09385` (`Analysis of PDEs & Water Waves (math.AP)`)
- **Contribution:** [#24117 — `contributions/2026-12-10_two_layer_stokes_acoustic/NOTE.md`](../contributions/2026-12-10_two_layer_stokes_acoustic/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26668` | **Verifier SHA-256:** `30c8c6a0e51ea4dcc0cd26bc5ed7a338ccfcb27e018d44cd7d481ccdf8542245`
- **Verification:** **CLEAN PASS** — `python -W error verify_two_layer_stokes.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TwoLayerStokesAcoustic.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering AM-GM acoustic resonance minima at beta=2, spectral threshold Omega^2 >= 0, and linear phase relations
- Formalized 20 Init-only Lean 4.36.0 theorems including acoustic_envelope_am_gm, acoustic_envelope_scaled, and stokes_phase_linear_rel (ALL_ZERO_BAD)
