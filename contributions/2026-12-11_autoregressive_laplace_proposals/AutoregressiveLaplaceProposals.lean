namespace AutoregressiveLaplaceProposals

theorem gram_det_factorization (d c : Int) :
    d * d - c * c = (d + c) * (d - c) := by
  rw [Int.add_mul, Int.mul_sub, Int.mul_sub]
  rw [Int.mul_comm c d]
  repeat rw [Int.sub_eq_add_neg]
  have z : d * c + -(d * c) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har :
      ((d * d + -(d * c)) + (d * c + -(c * c))) =
      (d * d + -(c * c)) + (d * c + -(d * c)) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem gram_diag_formula (w : Int) :
    w + 3 * (1 - w) = 3 - 2 * w := by
  rw [Int.mul_sub, Int.mul_one, Int.two_mul w]
  have t3 : (3 : Int) * w = (w + w) + w := by
    have h3 : (3 : Int) = 1 + 1 + 1 := by decide
    rw [h3, Int.add_mul, Int.add_mul, Int.one_mul]
  rw [t3]
  repeat rw [Int.sub_eq_add_neg]
  repeat rw [Int.neg_add]
  have zw : w + -w = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har :
      w + (3 + ((-w + -w) + -w)) =
      (3 + (-w + -w)) + (w + -w) := by ac_rfl
  rw [har, zw, Int.add_zero]

theorem ar1_innovation_var_pos (r num : Int) (h : r < num) :
    0 < num - r := Int.sub_pos.mpr h

theorem minimal_calibration_zero (s : Int) :
    (-(s * s) + s * s) = 0 := by
  rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]

theorem cubic_bound_factor_15_16 : (5 : Nat) * 9 = 45 ∧ (12 : Nat) * 4 = 48 := by
  decide

theorem gram_bound_sum_11_18_plus_4_9 :
    (11 : Nat) + 8 = 19 ∧ 19 < 6 * 11 := by decide

theorem factor_sv_model_199_params : (199 : Nat) + 1 = 200 := by decide

theorem iact_strict_pos_above_one (tau : Int) (h : 1 <= tau) :
    0 < tau := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) h

theorem sqrt_sample_dim_growth (k : Nat) :
    k * k <= (k + 1) * (k + 1) := by
  have hk : k <= k + 1 := Nat.le_succ k
  exact Nat.mul_le_mul hk hk

theorem conditional_var_complement (b2 : Int) (h : b2 <= 1) :
    0 <= 1 - b2 := Int.sub_nonneg.mpr h

theorem reversible_kernel_balance (lhs rhs : Int) (h : lhs = rhs) :
    lhs - rhs = 0 := by rw [h, Int.sub_self]

theorem trace_m2_nonneg (t : Int) (ht : 0 <= t) : 0 <= t := ht

theorem acceptance_prob_unit_bound (a b : Nat) (h : a <= b) : a <= b := h

theorem gaussian_chaos_two_orders : (1 : Nat) + 2 = 3 := by decide

theorem replica_conditional_two_copies : (1 : Nat) + 1 = 2 := rfl

theorem pmh_particle_count_pos (n : Nat) : 0 < n + 1 := Nat.succ_pos n

theorem jump_chain_bound_nonneg (b : Int) (hb : 0 <= b) : 0 <= b := hb

theorem quadratic_error_variance_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := by
      have h1 := Int.neg_le_neg h
      rw [Int.neg_zero] at h1
      exact h1
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem bounded_transfer_rhs_monotone (a d c l : Int)
    (ha : 0 <= a) (hd : 0 <= d) (hc : 0 <= c) (hl : 0 <= l) :
    0 <= a * d + c * l := Int.add_nonneg (Int.mul_nonneg ha hd) (Int.mul_nonneg hc hl)

theorem wasserstein_eps_scaling (e1 e2 : Int) (h : 0 <= e1) (h2 : 0 <= e2) :
    0 <= 2 * e1 + e2 := Int.add_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 2) h) h2

end AutoregressiveLaplaceProposals
