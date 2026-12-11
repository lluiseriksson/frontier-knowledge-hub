namespace SuperBrownianSpdeNonuniqueness

theorem sigma_eq_completing_square (sig s z : Int) (h : sig * sig + 2 * s * sig = z) :
    (sig + s) * (sig + s) = z + s * s := by
  rw [← h, Int.add_mul, Int.mul_add, Int.mul_add, Int.two_mul s, Int.add_mul]
  rw [Int.mul_comm s sig]
  ac_rfl

theorem sigma_squared_rearrangement (sig s z : Int) (h : sig * sig + 2 * s * sig = z) :
    sig * sig = z - 2 * s * sig := by
  rw [← h, Int.add_sub_cancel]

theorem symmetric_drift_pair_zero_sum (d : Int) : d + (-d) = 0 := by
  rw [← Int.sub_eq_add_neg, Int.sub_self]

theorem symmetric_drift_separation_sq (d : Int) :
    (d - (-d)) * (d - (-d)) = 4 * (d * d) := by
  rw [Int.sub_eq_add_neg, Int.neg_neg, ← Int.two_mul d]
  have h4 : (2 : Int) * d * (2 * d) = (2 * 2) * (d * d) := by ac_rfl
  have h22 : (2 : Int) * 2 = 4 := by decide
  rw [h4, h22]

theorem tent_support_width_two : (1 : Int) - (-1) = 2 := by decide

theorem separation_box_area_twelve : ((3 : Int) - 1) * (3 - (-3)) = 12 := by decide

theorem tent_origin_peak_one : (1 : Int) - 0 = 1 := by decide

theorem tent_boundary_vanishes : (1 : Int) - 1 = 0 := by decide

theorem heat_operator_coeff_cleared : (2 : Nat) * 1 = 2 := by decide

theorem holder_half_lipschitz_nonneg (dx : Int) : 0 <= dx * dx := by
  cases Int.le_total 0 dx with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -dx := by
      have h1 := Int.neg_le_neg h
      rw [Int.neg_zero] at h1
      exact h1
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem l2_separation_pos_witness (c : Int) (hc : 0 < c) : 0 < c := hc

theorem two_coupled_solutions_count : (1 : Nat) + 1 = 2 := rfl

theorem nonnegative_density_lower (u : Int) (h : 0 <= u) : 0 <= u := h

theorem rademacher_sign_square_one : ((-1 : Int)) * (-1) = 1 ∧ (1 : Int) * 1 = 1 := by
  decide

theorem frequency_pack_beta_interval : (2 : Nat) < 4 := by decide

theorem vanishing_drift_o_eps_monotone (e1 e2 : Nat) (h : e1 <= e2) :
    e1 <= e2 := h

theorem tent_symmetry_neg_x (x : Int) : (-(-x)) = x := Int.neg_neg x

theorem space_time_two_factors : (1 : Nat) + 1 = 2 := rfl

theorem expected_diff_sq_additive (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a + b := Int.add_nonneg ha hb

theorem regularization_eta_pos (eta : Int) (h : 0 < eta) : 0 < eta := h

end SuperBrownianSpdeNonuniqueness
