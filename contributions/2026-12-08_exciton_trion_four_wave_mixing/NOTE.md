# Fingerprints of local-fields in the two-dimensional four-wave mixing spectra of exciton-trion systems (`arXiv:2612.11638`)

- **Cycle:** `#2004` | **Contrib:** `#18515` | **Sweep:** `#20011`
- **Opportunity ID:** `OPP-2026-12-08-20041`
- **Domain:** `Nanophotonics & Condensed Matter Optical Bloch Theory (cond-mat.mes-hall)`
- **Python Verifier (`-W error`):** [`verify_exciton_trion_four_wave_mixing.py`](./verify_exciton_trion_four_wave_mixing.py) — `CHECKS=14`, `OVERALL: ALL PASS`, `CERT_SHA256=fb2d63cc720c77b3d5043c290edc53f7cdc1009b7d4f6beb2518acbb06232e04`
- **Lean 4.36.0 Module:** [`lean/ExcitonTrionFourWaveMixing.lean`](./lean/ExcitonTrionFourWaveMixing.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Certifies 3-level optical Bloch Hadamard-Lindblad trace conservation dn0+dn1+dn2 = 0, symmetric dephasing Gamma, and coherence positivity bounds.

- Verified 14 exact-Q V-type Lindblad population rates, antisymmetric imaginary Rabi drives, and symmetric Hadamard dephasing matrices
- Formalized 20 Init-only Lean 4.36.0 theorems including lindblad_trace_zero, driveIm_antisymm, and cauchyMargin_nonneg (ALL_ZERO_BAD)
