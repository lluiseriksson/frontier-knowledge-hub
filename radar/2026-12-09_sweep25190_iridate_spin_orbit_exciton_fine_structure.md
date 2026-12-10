# Sweep #25190 — Crystal-controlled fine structure of spin-orbit excitons in LiIrF6 and CsIrF6 (`arXiv:2612.09994`, Cycle #2734)

- **Date:** 2026-12-09
- **Paper:** *Crystal-controlled fine structure of spin-orbit excitons in LiIrF6 and CsIrF6*, `arXiv:2612.09994` (`Condensed Matter & Materials Science, Iridate Spin-Orbit Excitons (cond-mat.str-el, cond-mat.mtrl-sci)`)
- **Contribution:** [#22754 — `contributions/2026-12-09_iridate_spin_orbit_exciton_fine_structure/NOTE.md`](../contributions/2026-12-09_iridate_spin_orbit_exciton_fine_structure/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25095` | **Verifier SHA-256:** `853faf32e4b14345f5d6e09251588cff330525c3d5fb3ed1f4f3175ba0afb52c`
- **Verification:** **CLEAN PASS** — `python -W error verify_iridate_spin_orbit.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true IridateSpinOrbitExciton.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites over J=1 crystal-field traces, exact Shapley attributions summing to 36, and weak-field limits delta_TA = D/2
- Formalized 20 Init-only Lean 4.36.0 theorems including hEff_trigonal_traceless, shapley3_efficiency, and trigonal_energy_reconstruction (ALL_ZERO_BAD)
