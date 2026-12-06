# Cycle #1009 - Scully-Zhu (arXiv:2510.22502): Characteristic 2 Quadrics, Motivic Decomposition Type, and Pfister Neighbours

- **Source:** arXiv:2510.22502 (*Rationality of cycles modulo 2 on products of generically smooth quadrics in characteristic 2*, Stephen Scully & Guangzhao Zhu).
- **Topic:** Extension of Karpenko's correspondence algebra `Ch-bar(Y)` and Vishik's motivic decomposition type `MDT(phi)` to arbitrary products of generically smooth anisotropic quadrics and degenerate nonquasilinear quadratic forms in `char(F) = 2`.
- **Key Verified Facts:**
  - Nondefective degenerate forms of type `(r, s)` have `dim(phi) = 2r + s`, minimal nonsingular completion `>= 2(r + s)` with complement of dimension `s`, and obey the characteristic-2 Witt identities `sigma + ql(sigma) ~ sigma` and `sigma + sigma ~ ql(sigma)` (`H \perp H` for nonsingular `sigma`).
  - Zero-float Python verification over `F_2` and `F_4` confirms exact Witt equivalence, symplectic/quadratic matrix transformations, nonsingular completion bounds, and Vishik `MDT` partition invariants.
  - 20 Lean 4 theorems formally check type `(r, s)` dimension bounds, complement counts, and projective quadric dimension arithmetic in pure constructive `Nat`.
