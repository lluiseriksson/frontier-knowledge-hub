# Flexibility of Total Coordinate Spaces (`arXiv:2612.11569`)

Pure-stdlib exact polynomial/derivation verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of flexibility of Cox realizations and total coordinate spaces (arXiv:2612.11569):

- Exact verification over $\mathbb{Q}[x_1,\dots,x_n]$ of locally nilpotent derivations ($\mathrm{LND}$) Leibniz rules, nilpotency orders, and Makar–Limanov kernel intersections.
- Exact dimension bounds for tangent-space generation $T_y Y = T_y(Ny) + W(Y,N,y)$ and codimension-$\ge 2$ quasitorus quotient freeness invariants.

## Files
- `verify_flexibility_total_coordinate_spaces.py` — pure-stdlib zero-float LND & Cox quotient verifier.
- `lean/FlexibilityTotalCoordinateSpaces.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
