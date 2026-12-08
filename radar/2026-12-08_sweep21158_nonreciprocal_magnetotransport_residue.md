# Sweep #21158 — Quantum geometry of nonreciprocal magnetotransport in static and oscillating magnetic fields (`arXiv:2612.11156`, Cycle #2261)

- **Date:** 2026-12-08
- **Paper:** *Quantum geometry of nonreciprocal magnetotransport in static and oscillating magnetic fields*, `arXiv:2612.11156` (`Quantum Magnetotransport & Matsubara Diagrammatics (cond-mat.mes-hall, quant-ph)`)
- **Contribution:** [#19197 — `contributions/2026-12-08_nonreciprocal_magnetotransport_residue/NOTE.md`](../contributions/2026-12-08_nonreciprocal_magnetotransport_residue/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-21188` | **Verifier SHA-256:** `64f2fecbb51f49d266abc0dcbb7f45bc5624a72d8ecac9e602a62b2337908e9b`
- **Verification:** **CLEAN PASS** — `python -W error verify_nonreciprocal_magnetotransport_residue.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NonreciprocalMagnetotransportResidue.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Green-function Matsubara frequency sectors confirming exact pole-residue cancellation
- Formalized 20 Init-only Lean 4.36.0 theorems including matsuPair_factored, matsuPair_antisym_opposite, and leviAnti_antisym (ALL_ZERO_BAD)
