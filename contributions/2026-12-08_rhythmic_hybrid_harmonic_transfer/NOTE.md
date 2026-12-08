# Input-Output Identification of Rhythmic Hybrid Dynamical Systems via Discrete-Time Harmonic Transfer (`arXiv:2612.11291`)

- **Cycle:** `#1878` | **Contrib:** `#18389` | **Sweep:** `#19885`
- **Opportunity ID:** `OPP-2026-12-08-19915`
- **Domain:** `Hybrid Dynamical Systems & Control (eess.SY)`
- **Python Verifier (`-W error`):** [`verify_rhythmic_hybrid_harmonic_transfer.py`](./verify_rhythmic_hybrid_harmonic_transfer.py) — `CHECKS=16`, `OVERALL: ALL PASS`, `CERT_SHA256=f9ef2c6ee73d8c9b9fc7962ea2ffd2921dd1aaaf46ea13b2630233ad4bc46ac6`
- **Lean 4.36.0 Module:** [`lean/RhythmicHybridHarmonicTransfer.lean`](./lean/RhythmicHybridHarmonicTransfer.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes Poincare-section monodromy spectral invariance, unitary DFT Kronecker harmonic transfer correspondence H_m(z), and shared lifted poles a(z^N).

- Verified exact Q Newton-Girard trace invariants tr((AB)^k) == tr((BA)^k), cofactor characteristic polynomial relation, N=2 Hadamard harmonic lifts, and pole degrees
- Formalized 20 Init-only Lean 4.36.0 theorems for 2x2 rectangular trace cyclicity tr(AB)=tr(BA), Hadamard alias cancellation, and lifted denominator degrees (ALL_ZERO_BAD)
