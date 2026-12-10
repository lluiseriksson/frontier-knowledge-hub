# Searching for the Odderon in Diffractive pi+pi- Production (`arXiv:2612.09033`)

- **Cycle:** `#3106` | **Contrib:** `#24996` | **Sweep:** `#27787`
- **Opportunity ID:** `OPP-2026-12-10-27692`
- **Domain:** `High Energy Physics - Phenomenology (hep-ph)`
- **Python Verifier (`-W error`):** [`verify_odderon_diffractive_dipole.py`](./verify_odderon_diffractive_dipole.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e5b227f82c10f74024c52311e3ddd1f0fdab4c2ca10c4b04f662b9a3880ec925`
- **Lean 4.36.0 Module:** [`OdderonDiffractiveDipole.lean`](./OdderonDiffractiveDipole.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies C-even Pomeron P_{12} and C-odd Odderon O_{12} dipole decomposition eq:dipole, zero Pomeron-Odderon cross interference, and BKP kernel positivity/scaling.

- Verified 3 exact-Q QCD-dipole suites confirming exact P_{12}/O_{12} Hermitian reconstruction, 2D coordinate-exchange interference cancellation, and scale invariance of BKP dipole kernel
- Formalized 20 Init-only Lean 4.36.0 theorems including vector_norm_sq_triangle_cleared, pomeron_odderon_sum_reconstruct, and c_parity_cross_term_vanishes (ALL_ZERO_BAD)
