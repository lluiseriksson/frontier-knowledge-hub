# Sweep #20654 — Time-dependent population statistics of gravitational-wave driven compact binaries (`arXiv:2612.11275`, Cycle #2202)

- **Date:** 2026-12-08
- **Paper:** *Time-dependent population statistics of gravitational-wave driven compact binaries*, `arXiv:2612.11275` (`Gravitational-Wave Compact Binary Populations (gr-qc)`)
- **Contribution:** [#18868 — `contributions/2026-12-08_peters_mathews_eccentric_decay/NOTE.md`](../contributions/2026-12-08_peters_mathews_eccentric_decay/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20684` | **Verifier SHA-256:** `cf6684717321e5ee9d75212cf95b18c18961a4e0c3e9378c402fa35640bf7f51`
- **Verification:** **CLEAN PASS** — `python -W error verify_peters_mathews_eccentric_decay.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PetersMathewsEccentricDecay.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q eccentric compact binaries confirming quadrupole Peters-Mathews numerator bounds and mass symmetry
- Formalized 20 Init-only Lean 4.36.0 theorems including pmPoly_mono, pmPoly_le_unit, and chirpMassFactor_mono_left (ALL_ZERO_BAD)
