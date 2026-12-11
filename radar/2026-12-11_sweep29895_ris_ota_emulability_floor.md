# Sweep #29895 — On the Physical Emulability of RIS-Assisted Over-the-Air Neural Computation (`arXiv:2612.15405`, Cycle #3434)

- **Date:** 2026-12-11
- **Paper:** *On the Physical Emulability of RIS-Assisted Over-the-Air Neural Computation*, `arXiv:2612.15405` (`Information Theory (cs.IT); Emerging Technologies (cs.ET); Machine Learning (cs.LG)`)
- **Contribution:** [#26804 — `contributions/2026-12-11_ris_ota_emulability_floor/NOTE.md`](../contributions/2026-12-11_ris_ota_emulability_floor/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-29800` | **Verifier SHA-256:** `20b95af503997160cae0678f751b9acc5678a18e6c021bc40cffee5292f60fe4`
- **Verification:** **CLEAN PASS** — `python -W error verify_ris_ota_emulability_floor.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RisOtaEmulabilityFloor.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q RIS-WPNN suites confirming orthogonal S_C subspace projection & Pythagoras floor E_str=20, Cauchy-Riemann zero-floor condition, and SNR regime crossover
- Formalized 20 Init-only Lean 4.36.0 theorems including complex_projection_pythagoras_diagonal, structural_floor_lower_bound_diag, and structural_floor_zero_iff_complex (ALL_ZERO_BAD)
