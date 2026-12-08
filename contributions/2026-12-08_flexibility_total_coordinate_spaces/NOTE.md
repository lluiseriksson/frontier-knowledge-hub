# Flexibility of Total Coordinate Spaces (`arXiv:2612.11569`)

- **Cycle:** `#1808` | **Contrib:** `#18319` | **Sweep:** `#19815`
- **Opportunity ID:** `OPP-2026-12-08-19845`
- **Domain:** `Algebraic Geometry (math.AG)`
- **Python Verifier (`-W error`):** [`verify_flexibility_total_coordinate_spaces.py`](./verify_flexibility_total_coordinate_spaces.py) — `CHECKS=38`, `OVERALL: ALL PASS`, `CERT_SHA256=1137676ebaea1aacaae7c2e519b7fe2c3f2cb8041ce5e92027cad3425a93ec38`
- **Lean 4.36.0 Module:** [`lean/FlexibilityTotalCoordinateSpaces.lean`](./lean/FlexibilityTotalCoordinateSpaces.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Characterizes flexibility on Cox realizations q: Y -> X = Y // N via tangent space generation T_y Y = T_y(Ny) + W(Y,N,y), codimension >= 2 freeness, and LND Makar-Limanov invariants.

- Verified exact Q[x1,x2,x3] locally nilpotent derivation Leibniz identities, finite nilpotency index b + 2c + 1, invariant quadric kernel membership, and quotient dimension counts
- Formalized 20 Init-only Lean 4.36.0 theorems for Cox quotient dimension reconstruction, LND nilpotency monotonicity, and tangent-space generation bounds (ALL_ZERO_BAD)
