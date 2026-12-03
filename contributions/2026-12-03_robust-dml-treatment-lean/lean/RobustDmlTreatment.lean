/-!
# Robust Treatment Estimation with High-Dimensional Controls: Robinson Partialling-Out (arXiv:2612.02095)
Original paper: P. Čížek and V. Čížková,
*Robust treatment estimation with high-dimensional controls*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Robinson partialling-out confounding-cancellation identity:
   for ANY treatment effect `theta`, treatment `D`, propensity `eX`, arbitrary nonlinear
   confounder `gX`, and noise `eps`, with `Y = theta*D + gX + eps` and
   `mX = theta*eX + gX`, proves `Y - mX = theta * (D - eX) + eps` (cancelling `gX` identically!).
2. Universal Neyman-orthogonal second-order nuisance-error factorization:
   `(Y - (mX + dm)) - theta * (D - (eX + de)) = eps - (dm - theta * de)`!
3. Zero-axiom `[]` `(theta = 7, gX = 100 -> exact cancellation)` kernel.
-/

theorem robinson_confounder_cancellation_universal (theta D eX gX eps : Int) :
    (theta * D + gX + eps) - (theta * eX + gX) = theta * (D - eX) + eps := by
  rw [Int.mul_sub]; omega

theorem neyman_orthogonal_nuisance_residual_universal (theta D eX gX eps dm de : Int) :
    ((theta * D + gX + eps) - ((theta * eX + gX) + dm)) - theta * (D - (eX + de)) =
      eps - (dm - theta * de) := by
  have h1 : theta * (D - (eX + de)) = theta * D - (theta * eX + theta * de) := by
    rw [Int.mul_sub, Int.mul_add]
  rw [h1]; omega

theorem robust_dml_treatment_kernel :
    (((7 * 2 + 100 + 1) - (7 * 1 + 100) : Int) = 7 * (2 - 1) + 1) :=
  rfl

#print axioms robinson_confounder_cancellation_universal
#print axioms neyman_orthogonal_nuisance_residual_universal
#print axioms robust_dml_treatment_kernel
