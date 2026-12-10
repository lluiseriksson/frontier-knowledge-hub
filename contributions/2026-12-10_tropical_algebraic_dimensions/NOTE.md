# Tropical algebraic dimensions (`arXiv:2612.08734`)

- **Cycle:** `#3221` | **Contrib:** `#25476` | **Sweep:** `#28347`
- **Opportunity ID:** `OPP-2026-12-10-28252`
- **Domain:** `Algebraic Geometry (math.AG)`
- **Python Verifier (`-W error`):** [`verify_tropical_algebraic_dimensions.py`](./verify_tropical_algebraic_dimensions.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5cbe6eacdb653cf5c95aacc7366eff8312fa85f29b865ecf630931e3c098ac4f`
- **Lean 4.36.0 Module:** [`TropicalAlgebraicDimensions.lean`](./TropicalAlgebraicDimensions.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies quadratic tropical group action associativity u2.(u1.(x,t)) = (u1+u2).(x,t) eqn:action, finite projective chart boundary dimensions align:TC:TPS1/align:TC:TPS2, and affine relation vanishing align:prop:aX:leq:dimX.

- Verified 3 exact-Q tropical geometry suites confirming bilinear-quadratic group cocycle associativity & inverse, boundary strata dims [4,3,2,0], and affine null relations
- Formalized 20 Init-only Lean 4.36.0 theorems including tropical_quadratic_cocycle, tropical_action_inverse_x, and boundary_stratum_dim (ALL_ZERO_BAD)
