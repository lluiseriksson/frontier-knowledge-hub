# Sweep #28315 — Real surfaces with amoebas of maximal volume (`arXiv:2612.08825`, Cycle #3189)

- **Date:** 2026-12-10
- **Paper:** *Real surfaces with amoebas of maximal volume*, `arXiv:2612.08825` (`Algebraic Geometry (math.AG)`)
- **Contribution:** [#25444 — `contributions/2026-12-10_amoeba_maximal_volume_surfaces/NOTE.md`](../contributions/2026-12-10_amoeba_maximal_volume_surfaces/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28220` | **Verifier SHA-256:** `dc1eadfeada905ab053717c5638d2c9c392e42f0f14333d425cebca47b05d100`
- **Verification:** **CLEAN PASS** — `python -W error verify_amoeba_maximal_volume_surfaces.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AmoebaMaximalVolumeSurfaces.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q tropical/real algebraic surface suites confirming R_z criticality nullspace, d^{2k} Bezout mass bounds, and fixed-point saturation
- Formalized 20 Init-only Lean 4.36.0 theorems including regular_log_tangent_det_five, critical_log_tangent_nullspace, and amoeba_vol_le_mass_le_alpha (ALL_ZERO_BAD)
