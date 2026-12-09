# Sweep #23726 — Possible Omega-Omega-like dibaryons with heavy quarks (`arXiv:2612.10358`, Cycle #2605)

- **Date:** 2026-12-09
- **Paper:** *Possible Omega-Omega-like dibaryons with heavy quarks*, `arXiv:2612.10358` (`High Energy & Nuclear Quark Models (hep-ph, nucl-th)`)
- **Contribution:** [#21495 — `contributions/2026-12-09_heavy_dibaryon_color_model/NOTE.md`](../contributions/2026-12-09_heavy_dibaryon_color_model/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23631` | **Verifier SHA-256:** `c4b1e48508b9afef6863fa46ad68f211250be0c129d4ed110168726af9849191`
- **Verification:** **CLEAN PASS** — `python -W error verify_heavy_dibaryon_color_model.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HeavyDibaryonColorModel.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q internal kinetic CM subtraction (11/4), 3-quark/6-quark color singlet Casimir pair sums (-8, -16), and confinement potential checks
- Formalized 20 Init-only Lean 4.36.0 theorems including kinetic_cm_lagrange_identity, kinetic_cm_residual_nonneg, and yukawa_cutoff_denom_pos (ALL_ZERO_BAD)
