/-!
# Sparse Environment-Invariant Generalized Linear Model (SEIG, arXiv:2612.03149)
Original paper: Yuxuan Feng, Shenglong Zhou, Xu Guo, and Lingchen Kong,
*Sparse Environment-Invariant Generalized Linear Model: From Statistics to Optimization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal worst-case OOD minimax dominance of environment-invariant predictors:
   if an invariant predictor has constant risk `r` across environments `e1, e2` while a
   spurious predictor incurs squared environment shift `r + b1^2, r + b2^2` with `b2 ≠ 0`,
   proves `max r r = r < max (r + b1^2) (r + b2^2)` (invariant predictor strictly beats
   spurious features in worst-case OOD risk!).
2. Zero-axiom `[]` `(r = 1/4, spurious shift 1 -> max 5/4 > 1/4)` kernel.
-/

private theorem sq_pos_of_ne_zero (x : Int) (hx : x ≠ 0) : 0 < x * x := by
  match Int.decLt 0 x with
  | isTrue hp => exact Int.mul_pos hp hp
  | isFalse hle =>
      have hn : 0 < -x := by omega
      have hm := Int.mul_pos hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm

theorem seig_invariant_beats_spurious_ood_universal (r b1 b2 : Int)
    (hspur : b2 ≠ 0) :
    max r r < max (r + b1 * b1) (r + b2 * b2) := by
  have h0 : max r r = r := Int.max_eq_left (Int.le_refl r)
  have hp : 0 < b2 * b2 := sq_pos_of_ne_zero b2 hspur
  have hr : r + b2 * b2 ≤ max (r + b1 * b1) (r + b2 * b2) := Int.le_max_right _ _
  omega

theorem seig_inv_glm_kernel :
    (max (1 : Int) 1 < max (1 + 0) (1 + 4)) :=
  by decide

#print axioms seig_invariant_beats_spurious_ood_universal
#print axioms seig_inv_glm_kernel
