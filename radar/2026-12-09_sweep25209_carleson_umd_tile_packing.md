# Sweep #25209 — Carleson's theorem in every UMD space (`arXiv:2612.09966`, Cycle #2753)

- **Date:** 2026-12-09
- **Paper:** *Carleson's theorem in every UMD space*, `arXiv:2612.09966` (`Harmonic & Functional Analysis, UMD Carleson Tile Packing (math.CA, math.FA)`)
- **Contribution:** [#22773 — `contributions/2026-12-09_carleson_umd_tile_packing/NOTE.md`](../contributions/2026-12-09_carleson_umd_tile_packing/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25114` | **Verifier SHA-256:** `1fd68ee4fb45adfb192322f45a1b7d9cd6c78ee4f69b9a1f34b9fc8a35b45a09`
- **Verification:** **CLEAN PASS** — `python -W error verify_carleson_umd_packing.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CarlesonUMDSpaces.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites over J=0..2 Carleson separation ([128,128,128]), SP_q ell^3 <= ell^2 packing (23/64 < 9/8), and all 16 UMD sign flips
- Formalized 20 Init-only Lean 4.36.0 theorems including umd_sign_flip_sum3_invariant, spqTerm_cube_le_sq_unit, and shadowGap_telescope3 (ALL_ZERO_BAD)
