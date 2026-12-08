# Sweep #20641 — Countering Scattering Using Near-Field Structured Beams at Sub-Terahertz Frequencies (`arXiv:2612.11399`, Cycle #2189)

- **Date:** 2026-12-08
- **Paper:** *Countering Scattering Using Near-Field Structured Beams at Sub-Terahertz Frequencies*, `arXiv:2612.11399` (`Sub-THz Electromagnetics & Physical Optics Scattering (eess.SP)`)
- **Contribution:** [#18855 — `contributions/2026-12-08_sub_thz_physical_optics_surface_current/NOTE.md`](../contributions/2026-12-08_sub_thz_physical_optics_surface_current/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20671` | **Verifier SHA-256:** `41c488a64f60216bb3189c12befc9f8af5e525429e647f092a988fc1742a81b8`
- **Verification:** **CLEAN PASS** — `python -W error verify_sub_thz_physical_optics_surface_current.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SubThzPhysicalOpticsSurfaceCurrent.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q 3D physical-optics cross-product surface currents checking normal and magnetic orthogonality
- Formalized 20 Init-only Lean 4.36.0 theorems including poCurrDotNorm_zero, normDotTan_zero, and normSq2D_ge_one (ALL_ZERO_BAD)
