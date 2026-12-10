# Carleson's theorem in every UMD space (`arXiv:2612.09966`)

- **Cycle:** `#2753` | **Contrib:** `#22773` | **Sweep:** `#25209`
- **Opportunity ID:** `OPP-2026-12-09-25114`
- **Domain:** `Harmonic & Functional Analysis, UMD Carleson Tile Packing (math.CA, math.FA)`
- **Python Verifier (`-W error`):** [`verify_carleson_umd_packing.py`](./verify_carleson_umd_packing.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1fd68ee4fb45adfb192322f45a1b7d9cd6c78ee4f69b9a1f34b9fc8a35b45a09`
- **Lean 4.36.0 Module:** [`lean/CarlesonUMDSpaces.lean`](./lean/CarlesonUMDSpaces.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 2^{J+10} tile separation scales (128), single-tile packing SP_q monotonicity (23/64 < 9/8), and UMD sign-flip norm invariance (433/144).

- Verified 3 exact-Q suites over J=0..2 Carleson separation ([128,128,128]), SP_q ell^3 <= ell^2 packing (23/64 < 9/8), and all 16 UMD sign flips
- Formalized 20 Init-only Lean 4.36.0 theorems including umd_sign_flip_sum3_invariant, spqTerm_cube_le_sq_unit, and shadowGap_telescope3 (ALL_ZERO_BAD)
