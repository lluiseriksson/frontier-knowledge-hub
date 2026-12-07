# Permutahedral classes and the Hodge–Riemann relations for matroids (arXiv:2612.07842)

- **Author:** Spencer Backman (`math.CO`, `math.AG`)
- **Pure-stdlib zero-float verifier:** [verify_backman_permutahedral_hodge_riemann.py](verify_backman_permutahedral_hodge_riemann.py) — `29/29` exact Feichtner–Yuzvinsky Chow-ring, admissible-flag, and graphic-matroid checks pass (`CERT_SHA256=f2ac837ac41afdac1250ed33c23c347ed64cd44c7da4c46768d40a4b92511203`).
  - Verifies `lem:extreme-h` ($h_F = 0$ for all rank-1 flats via atom-flat cancellation), `def:admissible-flag` exponent sum $r - 2p + 1$, and exact `Fraction` Hodge–Riemann intersection pairing ($\deg x_L^2 = -1$, $\deg x_p^2 = 2 - n$, $\deg \alpha^2 = 1$, $\deg x_p x_q = 0$) across $U_{3,4}..U_{3,7}$, $U_{4,6}, U_{5,7}$, and graphic matroid $M(K_4)$.
- **Lean 4.36.0 kernel:** [BackmanPermutahedralHodgeRiemann.lean](lean/BackmanPermutahedralHodgeRiemann.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
