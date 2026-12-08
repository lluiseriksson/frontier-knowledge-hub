# Time-dependent population statistics of gravitational-wave driven compact binaries (`arXiv:2612.11275`)

- **Cycle:** `#2202` | **Contrib:** `#18868` | **Sweep:** `#20654`
- **Opportunity ID:** `OPP-2026-12-08-20684`
- **Domain:** `Gravitational-Wave Compact Binary Populations (gr-qc)`
- **Python Verifier (`-W error`):** [`verify_peters_mathews_eccentric_decay.py`](./verify_peters_mathews_eccentric_decay.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=cf6684717321e5ee9d75212cf95b18c18961a4e0c3e9378c402fa35640bf7f51`
- **Lean 4.36.0 Module:** [`lean/PetersMathewsEccentricDecay.lean`](./lean/PetersMathewsEccentricDecay.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Peters-Mathews quadrupole eccentricity enhancement polynomial 96 <= pmPoly(u) <= 425 and symmetric binary mass chirp factor.

- Verified 3 exact-Q eccentric compact binaries confirming quadrupole Peters-Mathews numerator bounds and mass symmetry
- Formalized 20 Init-only Lean 4.36.0 theorems including pmPoly_mono, pmPoly_le_unit, and chirpMassFactor_mono_left (ALL_ZERO_BAD)
