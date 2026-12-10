# Sweep #27787 — Searching for the Odderon in Diffractive pi+pi- Production (`arXiv:2612.09033`, Cycle #3106)

- **Date:** 2026-12-10
- **Paper:** *Searching for the Odderon in Diffractive pi+pi- Production*, `arXiv:2612.09033` (`High Energy Physics - Phenomenology (hep-ph)`)
- **Contribution:** [#24996 — `contributions/2026-12-10_odderon_diffractive_dipole/NOTE.md`](../contributions/2026-12-10_odderon_diffractive_dipole/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27692` | **Verifier SHA-256:** `e5b227f82c10f74024c52311e3ddd1f0fdab4c2ca10c4b04f662b9a3880ec925`
- **Verification:** **CLEAN PASS** — `python -W error verify_odderon_diffractive_dipole.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true OdderonDiffractiveDipole.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q QCD-dipole suites confirming exact P_{12}/O_{12} Hermitian reconstruction, 2D coordinate-exchange interference cancellation, and scale invariance of BKP dipole kernel
- Formalized 20 Init-only Lean 4.36.0 theorems including vector_norm_sq_triangle_cleared, pomeron_odderon_sum_reconstruct, and c_parity_cross_term_vanishes (ALL_ZERO_BAD)
