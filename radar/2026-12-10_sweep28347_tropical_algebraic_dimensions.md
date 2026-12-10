# Sweep #28347 — Tropical algebraic dimensions (`arXiv:2612.08734`, Cycle #3221)

- **Date:** 2026-12-10
- **Paper:** *Tropical algebraic dimensions*, `arXiv:2612.08734` (`Algebraic Geometry (math.AG)`)
- **Contribution:** [#25476 — `contributions/2026-12-10_tropical_algebraic_dimensions/NOTE.md`](../contributions/2026-12-10_tropical_algebraic_dimensions/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28252` | **Verifier SHA-256:** `5cbe6eacdb653cf5c95aacc7366eff8312fa85f29b865ecf630931e3c098ac4f`
- **Verification:** **CLEAN PASS** — `python -W error verify_tropical_algebraic_dimensions.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TropicalAlgebraicDimensions.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q tropical geometry suites confirming bilinear-quadratic group cocycle associativity & inverse, boundary strata dims [4,3,2,0], and affine null relations
- Formalized 20 Init-only Lean 4.36.0 theorems including tropical_quadratic_cocycle, tropical_action_inverse_x, and boundary_stratum_dim (ALL_ZERO_BAD)
