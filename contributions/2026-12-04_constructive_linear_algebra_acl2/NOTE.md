# Cycle #395 — arXiv:2612.05738: A Formalization of Elementary Linear Algebra: Part III

- **Author:** David M. Russinoff
- **Target:** `arXiv:2612.05738` (`cs.LO`) — *A Formalization of Elementary Linear Algebra: Part III*
- **Contribution Directory:** `contributions/2026-12-04_constructive_linear_algebra_acl2/`
- **Verifier:** `verify_constructive_linear_algebra_acl2.py` (pure Python stdlib + `fractions.Fraction`, **zero floats**, constructive RREF `(ar, P)` over `Q` and `F_p`, exact `vdep-coeffs` linear-dependence witnesses, `vunspanned` / `extend-to-basis`, bijective `lin-inv`, `kbasis` / `ibasis` rank-nullity `kdim + idim = vdim`, and executable Sec. 7 algebraic minimal polynomial extraction on `Q(sqrt 2 + sqrt 3)`!)
- **Formalization:** `ConstructiveLinearAlgebraAcl2.lean` (`20` constructive Lean 4.36.0 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`)

## Verified Components

1. **Constructive RREF & Exact Dependency Witnesses (`Sec. 3`, `vcoords`, `vdepp-vcomb-v0`):**
   - Verified `row_reduce(A) -> (AR, P, lead_inds, free_inds)` satisfies `P * A = AR`, `P` invertible (`det P != 0`), and `|lead_inds| + |free_inds| = ncols` over both `Q` (`Fraction`) and prime finite fields `F_5, F_7`.
   - Verified `vdep_coeffs(l)` (`last row of P` when rank `< len(l)`) extracts a guaranteed nonzero scalar tuple `c` satisfying `sum c_i l_i = 0`, and `extend_to_basis(l)` strictly terminates in `vdim - len(l)` steps using `free_inds[0]`.
2. **Constructive Linear Map Matrix & Bijective Inverse (`Sec. 4`, `lin-mat-lin`, `lin-lin-inv`):**
   - Verified `coords_W(lin(x)) == coords_V(x) * M_lin` and proved that when `vdim == wdim == row_rank(M_lin)`, `lin_inv(y)` recovers `lin(lin_inv(y)) = y` and `lin_inv(lin(x)) = x` across random `3x3` and `4x4` transformations over `Q` and `F_7`.
3. **Algorithmic Kernel Basis, Image Basis, & Rank-Nullity (`Sec. 6`, `kbasis-spans`, `ibasis-spans`, `idim = vdim - kdim`):**
   - Constructed `kbasis` verbatim from Eq. (761)-(797) (`kbasis-coord(i, j)` for `j in free_inds(M^T)`), verified `M * v = 0` for every basis vector, verified `kcoords(x)` reconstructs arbitrary kernel vectors, extended `kbasis` to a full domain basis `extend-kbasis`, took images of the first `idim = vdim - kdim` vectors as `ibasis`, and checked `kdim + idim == vdim` across degenerate & full-rank maps in dims `2..5`.
4. **Finite Field Extension Algebraicity (`Sec. 7`, `F = Q`, `E = Q(sqrt 2)` & `Q(sqrt 2 + sqrt 3)`):**
   - Applied `vdepp_vcomb_v0` constructively to `[1, alpha, alpha^2]` (`Q(sqrt 2)`) and `[1, beta, beta^2, beta^3, beta^4]` (`Q(sqrt 2 + sqrt 3)`), recovering the exact minimal annihilating polynomials `t^2 - 2 = 0` and `t^4 - 10 t^2 + 1 = 0` purely from RREF across `12` matrix-field combinations (`Q`, `F_5`, `F_7`).
- **Certificate SHA-256:** `0a8d44e7f970e6d6e1231ed2fdc43e7ec3e179a2909dfeabe7aca45f66291317` (`OVERALL: ALL PASS`, `PY_EXIT=0`, `LEAN_EXIT=0`, `20/20`, `0 Classical.choice`).
