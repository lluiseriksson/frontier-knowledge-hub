# Sweep #25745 — Xi_b^0 -> Xi^0 J/psi and Xi_b^0 -> Xi^0 psi(2S) decays in the light-front quark model (`arXiv:2612.09714`, Cycle #2844)

- **Date:** 2026-12-10
- **Paper:** *Xi_b^0 -> Xi^0 J/psi and Xi_b^0 -> Xi^0 psi(2S) decays in the light-front quark model*, `arXiv:2612.09714` (`High Energy Particle Physics, Light-Front Quark Model Decays (hep-ph)`)
- **Contribution:** [#23234 — `contributions/2026-12-10_xib0_charmonium_lfqm_decays/NOTE.md`](../contributions/2026-12-10_xib0_charmonium_lfqm_decays/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25650` | **Verifier SHA-256:** `f6b7018d70dbea57f168a6bd0b5aa078340cc38879af90d7f7951cb20e0ae9a9`
- **Verification:** **CLEAN PASS** — `python -W error verify_xib0_charmonium_decays.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true XiB0CharmoniumLFQM.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering Kallen triangle factorizations, polarization conservation, LFQM invariant mass M_0^2 identity, and R_psi(2S)/J/psi 1-sigma agreement
- Formalized 20 Init-only Lean 4.36.0 theorems including energy_diff_independent_of_pc, kallen_equal_ab_square, and pseudoscalar_phase_factor_monotone (ALL_ZERO_BAD)
