# Sweep #25214 — Hyperboloidal evolution of binary black hole systems (`arXiv:2612.09955`, Cycle #2758)

- **Date:** 2026-12-09
- **Paper:** *Hyperboloidal evolution of binary black hole systems*, `arXiv:2612.09955` (`General Relativity & Numerical Relativity, Hyperboloidal BBH Compactification (gr-qc)`)
- **Contribution:** [#22778 — `contributions/2026-12-09_hyperboloidal_bbh_compactification/NOTE.md`](../contributions/2026-12-09_hyperboloidal_bbh_compactification/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25119` | **Verifier SHA-256:** `99bd83542c0d5defbc4151223bf702d4ec9dd5fea8c692dfe8fa891fc58e51be`
- **Verification:** **CLEAN PASS** — `python -W error verify_hyperboloidal_bbh.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HyperboloidalBBHCompactification.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites over the 13th-degree C^6 hyperboloidal weight (B(7,7)^-1 = 12012), scri+ null gauge cancellation, and Z4c tracelessness
- Formalized 20 Init-only Lean 4.36.0 theorems including betaIntegrand_symm, scriNullChar_zero_when_matched, and scriNullChar_scale_abar (ALL_ZERO_BAD)
