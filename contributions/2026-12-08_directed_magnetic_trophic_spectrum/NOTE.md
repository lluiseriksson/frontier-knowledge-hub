# Measuring Directed Documentation Structure with Normalized Magnetic Spectra (`arXiv:2612.11515`)

- **Cycle:** `#2106` | **Contrib:** `#18772` | **Sweep:** `#20558`
- **Opportunity ID:** `OPP-2026-12-08-20588`
- **Domain:** `Directed Graph Magnetic Spectra & Trophic Incoherence (cs.SI, cs.IR, cs.SE)`
- **Python Verifier (`-W error`):** [`verify_directed_magnetic_trophic_spectrum.py`](./verify_directed_magnetic_trophic_spectrum.py) — `CHECKS=5`, `OVERALL: ALL PASS`, `CERT_SHA256=dad788ba640fa885f4685532ff91f5dab1a6a2d5b28cb5f8fc9e93652799cb2c`
- **Lean 4.36.0 Module:** [`lean/DirectedMagneticTrophicSpectrum.lean`](./lean/DirectedMagneticTrophicSpectrum.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies symmetrized degree conservation W = 1/2(A + A^T), nonnegative trophic incoherence F_0 >= 0, and global gauge/shift invariance.

- Verified 5 exact-Q directed DAG/cycle trophic incoherence evaluations and Hermitian weight matrix degree sums
- Formalized 20 Init-only Lean 4.36.0 theorems including symNum_pair_conserve, trophicTerm_shift, and edgePhaseGap_zero_at_theta (ALL_ZERO_BAD)
