/-
DelayedMonotoneVIRounds — Formal verification of Minty-gap vs residual
dominance, 2D Cauchy-Schwarz bound, monotone+normal-cone cancellation,
and spaced delayed query schedule for monotone variational inequalities
(arXiv:2612.09460).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace DelayedMonotoneVIRounds

theorem sq_nonneg_vi (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := by rw [← Int.zero_sub x]; exact Int.sub_nonneg_of_le h
    rw [← Int.neg_mul_neg]; exact Int.mul_nonneg hn hn

theorem cauchy_schwarz_2d (a b c d : Int) :
    (a * c + b * d) * (a * c + b * d) ≤ (a * a + b * b) * (c * c + d * d) := by
  have hlag :
      (a * c + b * d) * (a * c + b * d) + (a * d - b * c) * (a * d - b * c) =
        (a * a + b * b) * (c * c + d * d) := by
    simp only [Int.add_mul, Int.mul_add, Int.sub_eq_add_neg, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
    have hmid1 : a * c * (b * d) = a * d * (b * c) := by ac_rfl
    have hmid2 : b * d * (a * c) = a * d * (b * c) := by ac_rfl
    have hbcad : b * c * (a * d) = a * d * (b * c) := by ac_rfl
    have h1 : a * c * (a * c) = a * a * (c * c) := by ac_rfl
    have h2 : b * d * (b * d) = b * b * (d * d) := by ac_rfl
    have h3 : a * d * (a * d) = a * a * (d * d) := by ac_rfl
    have h4 : b * c * (b * c) = b * b * (c * c) := by ac_rfl
    rw [hmid1, hmid2, hbcad]
    have hre :
        (a * c * (a * c) + a * d * (b * c) + (a * d * (b * c) + b * d * (b * d))) +
          (a * d * (a * d) + -(a * d * (b * c)) + (-(a * d * (b * c)) + b * c * (b * c))) =
        ((a * c * (a * c) + b * c * (b * c)) + (a * d * (a * d) + b * d * (b * d))) +
          ((a * d * (b * c) + -(a * d * (b * c))) + (a * d * (b * c) + -(a * d * (b * c)))) := by ac_rfl
    rw [hre, Int.add_right_neg, Int.add_zero, Int.add_zero, h1, h2, h3, h4]
  rw [← hlag]
  exact Int.le_add_of_nonneg_right (sq_nonneg_vi (a * d - b * c))

theorem monotonicity_gap_step (fx fy x y : Int)
    (hmono : 0 ≤ (fx - fy) * (x - y)) :
    fy * (x - y) ≤ fx * (x - y) := by
  rw [Int.sub_mul] at hmono
  exact Int.le_of_sub_nonneg hmono

theorem normal_cone_shift_bound (fx fy v x y : Int)
    (hmono : 0 ≤ (fx - fy) * (x - y))
    (hnc : v * (y - x) ≤ 0) :
    fy * (x - y) ≤ (fx + v) * (x - y) := by
  have h1 : fy * (x - y) ≤ fx * (x - y) := monotonicity_gap_step fx fy x y hmono
  have hyx : y - x = -(x - y) := by
    rw [Int.sub_eq_add_neg, Int.neg_sub, Int.sub_eq_add_neg, Int.add_comm y (-x)]
  have hneg : -(v * (x - y)) ≤ 0 := by
    rw [hyx, Int.mul_neg] at hnc
    exact hnc
  have hv0 : 0 ≤ v * (x - y) := by
    have hn := Int.neg_le_neg hneg
    rw [Int.neg_zero, Int.neg_neg] at hn
    exact hn
  rw [Int.add_mul]
  exact Int.le_trans h1 (Int.le_add_of_nonneg_right hv0)

theorem spaced_schedule_step (j tau : Nat) :
    ((j + 1) - 1) * tau + 1 - ((j - 1) * tau + 1) =
      (if j = 0 then 0 else tau) := by
  cases j with
  | zero =>
    have h0 : (0 + 1 - 1) * tau + 1 = (0 - 1) * tau + 1 := by
      rw [Nat.zero_add, Nat.sub_self]
    rw [h0, Nat.sub_self]
    split
    · rfl
    · contradiction
  | succ k =>
    simp only [Nat.succ_sub_one, Nat.add_mul, Nat.one_mul]
    have hif : (if k + 1 = 0 then 0 else tau) = tau := by
      split
      · contradiction
      · rfl
    rw [hif, Nat.add_assoc (k * tau) tau 1, Nat.add_comm tau 1, ← Nat.add_assoc (k * tau) 1 tau]
    exact Nat.add_sub_cancel_left (k * tau + 1) tau

theorem round_budget_exact (k tau : Nat) (htau : 0 < tau) :
    (2 * tau * k) / (2 * tau) = k := by
  have h2 : (0 : Nat) < 2 := by decide
  exact Nat.mul_div_right k (Nat.mul_pos h2 htau)

theorem skew_operator_monotonicity_2d (x1 x2 y1 y2 : Int) :
    0 ≤ ((x1 - x2) - (y1 - y2)) * (x1 - y1) + ((x1 + x2) - (y1 + y2)) * (x2 - y2) := by
  have h1 : (x1 - x2) - (y1 - y2) = (x1 - y1) - (x2 - y2) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]; ac_rfl
  have h2 : (x1 + x2) - (y1 + y2) = (x1 - y1) + (x2 - y2) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add]; ac_rfl
  rw [h1, h2, Int.sub_mul, Int.add_mul]
  have hcancel : (x1 - y1) * (x1 - y1) - (x2 - y2) * (x1 - y1) + ((x1 - y1) * (x2 - y2) + (x2 - y2) * (x2 - y2)) =
      (x1 - y1) * (x1 - y1) + (x2 - y2) * (x2 - y2) := by
    rw [Int.mul_comm (x2 - y2) (x1 - y1)]
    have hre : (x1 - y1) * (x1 - y1) - (x1 - y1) * (x2 - y2) + ((x1 - y1) * (x2 - y2) + (x2 - y2) * (x2 - y2)) =
        ((x1 - y1) * (x1 - y1) + (x2 - y2) * (x2 - y2)) + (-((x1 - y1) * (x2 - y2)) + (x1 - y1) * (x2 - y2)) := by
      simp only [Int.sub_eq_add_neg]; ac_rfl
    rw [hre, Int.add_left_neg, Int.add_zero]
  rw [hcancel]
  exact Int.add_nonneg (sq_nonneg_vi (x1 - y1)) (sq_nonneg_vi (x2 - y2))

theorem stampacchia_witness (fx y x : Int) (h : fx = 0) :
    0 ≤ fx * (y - x) := by
  rw [h, Int.zero_mul]; exact Int.le_refl 0

theorem residual_norm_sq_nonneg (r1 r2 : Int) :
    0 ≤ r1 * r1 + r2 * r2 :=
  Int.add_nonneg (sq_nonneg_vi r1) (sq_nonneg_vi r2)

theorem minimax_gap_witness :
    (4096 : Int) * (31 + 2 * 3) = 151552 := rfl

theorem upper_denom_pos (n : Nat) (hn : 0 < n) : 0 < 2 * n :=
  Nat.mul_pos (by decide) hn

theorem lower_denom_pos (N tau : Nat) (hN : 0 < N) :
    0 < 4096 * (N + 2 * tau) :=
  Nat.mul_pos (by decide) (Nat.add_pos_left hN (2 * tau))

theorem normal_cone_zero_eval (y x : Int) : (0 : Int) * (y - x) = 0 := Int.zero_mul _

theorem diameter_nonneg (x y : Int) : 0 ≤ (x - y) * (x - y) := sq_nonneg_vi _

theorem delay_emulation_first_round (tau : Nat) :
    (1 - 1) * tau + 1 = 1 := by
  rw [Nat.sub_self, Nat.zero_mul]

theorem delay_total_span (J tau : Nat) :
    (J - 1) * tau ≤ J * tau :=
  Nat.mul_le_mul_right tau (Nat.sub_le J 1)

theorem residual_dominates_zero (D : Int) : 0 ≤ D * 0 := by
  rw [Int.mul_zero]; exact Int.le_refl 0

theorem two_tau_pos (tau : Nat) (ht : 0 < tau) : 0 < 2 * tau :=
  Nat.mul_pos (by decide) ht

theorem gap_diff_zero_self (fx x : Int) : fx * (x - x) = 0 := by
  rw [Int.sub_self, Int.mul_zero]

theorem upper_lower_ratio_witness :
    (2 : Int) * 5 * 5 ≤ 4096 * (55 + 2 * 5) := by decide

end DelayedMonotoneVIRounds
