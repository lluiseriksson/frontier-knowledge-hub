# Sweep #27774 — R-Functions, Darboux Transformations, and the Universality of Spectral Surgery (`arXiv:2612.09056`, Cycle #3093)

- **Date:** 2026-12-10
- **Paper:** *R-Functions, Darboux Transformations, and the Universality of Spectral Surgery*, `arXiv:2612.09056` (`Spectral Theory & Analysis of PDEs (math.SP; math.AP)`)
- **Contribution:** [#24983 — `contributions/2026-12-10_herglotz_r_functions/NOTE.md`](../contributions/2026-12-10_herglotz_r_functions/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27679` | **Verifier SHA-256:** `8cffa71b80971196dc99a852d17b478c3feda9abea65932275e62314e99c89e7`
- **Verification:** **CLEAN PASS** — `python -W error verify_herglotz_r_functions.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HerglotzRFunctions.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q rational spectral suites confirming Stieltjes atom Im R(x+iy) positivity, exact Cayley/Darboux -1/R(z) preservation, and convex cone linearity
- Formalized 20 Init-only Lean 4.36.0 theorems including cayley_transform_unit_disk, herglotz_intersection_real, and resolvent_denominator_pos (ALL_ZERO_BAD)
