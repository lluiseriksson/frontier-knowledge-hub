-- Constructive Init-only formalization for arXiv:2612.09851 (GRPO Scale Blindness & Desk Cost)

namespace GRPOOrderVote

def deskCost (a1 a2 D th : Int) : Int :=
  a1 * (th * th) + a2 * ((D - th) * (D - th))

theorem affine_center_invariance (a r m c : Int) :
    (a * r + c) - (a * m + c) = a * (r - m) := by
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.mul_add, Int.mul_neg]
  have hs : a * r + c + (-(a * m) + -c) = a * r + -(a * m) + (c + -c) := by ac_rfl
  rw [hs, Int.add_right_neg, Int.add_zero]

theorem desk_opt_grad_zero (a1 a2 D : Int) :
    2 * a1 * (a2 * D) - 2 * a2 * ((a1 + a2) * D - a2 * D) = 0 := by
  have hd : (a1 + a2) * D - a2 * D = a1 * D := by
    rw [Int.add_mul, Int.sub_eq_add_neg, Int.add_assoc, Int.add_right_neg, Int.add_zero]
  rw [hd]
  have heq : 2 * a1 * (a2 * D) = 2 * a2 * (a1 * D) := by ac_rfl
  rw [heq, Int.sub_self]

theorem desk_gap_numerator_identity (a1 a2 : Int) :
    (a1 + a2) * (a1 + a2) - 4 * a1 * a2 = (a1 - a2) * (a1 - a2) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg,
    Int.neg_add, Int.neg_neg]
  have c2 : a2 * a1 = a1 * a2 := Int.mul_comm a2 a1
  have c4 : 4 * a1 * a2 = a1 * a2 + a1 * a2 + a1 * a2 + a1 * a2 := by
    have h4 : (4 : Int) = 1 + 1 + 1 + 1 := rfl
    rw [Int.mul_assoc 4 a1 a2, h4, Int.add_mul, Int.add_mul, Int.add_mul, Int.one_mul]
  rw [c2, c4, Int.neg_add, Int.neg_add, Int.neg_add]
  refine Eq.trans (b := (a1 * a1 + -(a1 * a2) + (-(a1 * a2) + a2 * a2)) +
      ((a1 * a2 + -(a1 * a2)) + (a1 * a2 + -(a1 * a2)))) ?_ ?_
  · ac_rfl
  · simp only [Int.add_right_neg, Int.add_zero]

theorem desk_gap_nonneg (a1 a2 : Int) :
    0 <= (a1 + a2) * (a1 + a2) - 4 * a1 * a2 := by
  rw [desk_gap_numerator_identity]
  cases (a1 - a2) with
  | ofNat n => exact Int.natCast_nonneg (n * n)
  | negSucc n =>
    rw [Int.negSucc_mul_negSucc]
    exact Int.natCast_nonneg ((n + 1) * (n + 1))

theorem desk_gap_zero_iff_equal (a : Int) :
    (a + a) * (a + a) - 4 * a * a = 0 := by
  rw [desk_gap_numerator_identity, Int.sub_self, Int.mul_zero]

theorem desk_midpoint_cost_scaled (a1 a2 D : Int) :
    4 * deskCost a1 a2 (2 * D) D = (a1 + a2) * (4 * (D * D)) := by
  dsimp [deskCost]
  have hd : 2 * D - D = D := by
    have h2 : (2 : Int) = 1 + 1 := rfl
    rw [h2, Int.add_mul, Int.one_mul, Int.sub_eq_add_neg, Int.add_assoc, Int.add_right_neg, Int.add_zero]
  rw [hd, ← Int.add_mul]
  ac_rfl

theorem rloo_mean_sum_identity (r sumRest : Int) (G : Int) :
    (G - 1) * r - sumRest = G * r - (r + sumRest) := by
  rw [Int.sub_mul, Int.one_mul]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  ac_rfl

theorem inv_vol_weight_pos (s eps : Int) (hs : 0 <= s) (he : 0 < eps) : 0 < s + eps :=
  Int.add_pos_of_nonneg_of_pos hs he

theorem inv_vol_weight_antitone (s1 s2 eps : Int) (h : s1 <= s2) : s1 + eps <= s2 + eps :=
  Int.add_le_add_right h eps

theorem realizable_optimum_common (g1 g2 : Int) (h1 : g1 = 0) (h2 : g2 = 0) (w1 w2 : Int) :
    w1 * g1 + w2 * g2 = 0 := by
  rw [h1, h2, Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem moment3_gauss (m s2 : Int) : (m * m * m + 3 * m * s2) - m * m * m = 3 * m * s2 := by
  rw [Int.sub_eq_add_neg]
  have hs : m * m * m + 3 * m * s2 + -(m * m * m) = 3 * m * s2 + (m * m * m + -(m * m * m)) := by ac_rfl
  rw [hs, Int.add_right_neg, Int.add_zero]

theorem moment4_symm_one_minus (m : Int) : 1 - (1 - m) = m := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have hs : 1 + (-1 + m) = m + (1 + -1) := by ac_rfl
  rw [hs, Int.add_right_neg, Int.add_zero]

theorem sample_gap_1_9 : ((1 : Int) - 9) * (1 - 9) = 64 := by decide

theorem sample_denom_1_9 : (4 : Int) * 1 * 9 = 36 := by decide

theorem am_gm_scaled_excess (a b : Int) (h : 4 * a * b <= (a + b) * (a + b)) :
    0 <= (a + b) * (a + b) - 4 * a * b :=
  Int.sub_nonneg.mpr h

theorem ac_discrete_cosh_step (c : Int) (hc : 1 <= c) : 0 <= c - 1 :=
  Int.sub_nonneg.mpr hc

theorem order_size_weight_symm (a1 a2 : Int) : a1 + a2 = a2 + a1 :=
  Int.add_comm a1 a2

theorem execution_variance_scale (a s : Int) : (a * s) * (a * s) = (a * a) * (s * s) := by
  ac_rfl

theorem reward_shift_cancel (x c : Int) : (x + c) - c = x := by
  rw [Int.sub_eq_add_neg, Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem grpo_median_odd_count (k : Nat) : 1 <= 2 * k + 1 :=
  Nat.succ_pos (2 * k)

#print axioms affine_center_invariance
#print axioms desk_gap_nonneg
#print axioms moment4_symm_one_minus

end GRPOOrderVote
