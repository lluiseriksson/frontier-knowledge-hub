# Equivariant Wall-Crossing in Calabi-Yau Four Categories (arXiv:2507.05922)

- **Author:** Arkadij Bojko (`math.AG`, `math.RT`)
- **Pure-stdlib zero-float verifier:** [verify_bojko_cy4_equivariant_wallcrossing.py](verify_bojko_cy4_equivariant_wallcrossing.py) — `362/362` exact-Q checks pass (`CERT_SHA256=73908fd087bc95ee101eac8b188155b071e13a6426dbc83b8c319eb21d07d9e6`).
  - Exhaustively checks CY4 Euler pairing symmetry $\chi(v,w)=\chi(w,v)$, even virtual dimension $\mathrm{vdim}(v) = 2 - \chi(v,v) \equiv 0 \pmod 2$ across all $125$ lattice vectors, polarization identity, equivariant Laurent series $1/(z+u)$ truncation for $|z|>|u|$, Lie algebra $L_{\mathrm{loc},0}$ Jacobi identity, and Joyce $\tilde{U}$ partition commutator sums.
- **Lean 4.36.0 kernel:** [BojkoCy4EquivariantWallcrossing.lean](lean/BojkoCy4EquivariantWallcrossing.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
