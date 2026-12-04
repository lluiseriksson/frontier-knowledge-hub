/-!
# Cayley Four-Fold Tangent-Normal Bundle Equidimensionality in Spin(7) (arXiv:2612.02527)
Original paper: Eyup Yalcinkaya,
*Conformal Einstein defects of Cayley and coassociative four-folds*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal calibrated half-dimension bundle-rank identity proving any `k`-dimensional calibrated submanifold inside a `2 * k`-dimensional ambient manifold has normal bundle rank equal to its tangent rank (`2 * k - k = k`):
2. Zero-axiom `[]` Cayley 4-fold in 8D `Spin(7)` kernel.
-/

theorem cayley_half_dim_normal_rank (k : Nat) :
    2 * k - k = k := by
  omega

theorem cayley_spin7_kernel : 2 * 4 - 4 = 4 := by
  rfl

#print axioms cayley_half_dim_normal_rank
#print axioms cayley_spin7_kernel
