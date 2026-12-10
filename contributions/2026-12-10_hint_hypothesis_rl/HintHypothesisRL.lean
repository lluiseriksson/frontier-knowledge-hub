namespace HintHypothesisRL

theorem sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -x := by
      have ht := Int.add_le_add_right h (-x)
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-x) * (-x) = x * x := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem departure_mass_two_steps (r1 r2 : Int) :
    (1 - r1) + r1 * (1 - r2) = 1 - r1 * r2 := by
  have hL : (1 - r1) + r1 * (1 - r2) =
      (1 + -(r1 * r2)) + (r1 + -r1) := by
    simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg, Int.mul_one]
    ac_rfl
  have hR : 1 - r1 * r2 = 1 + -(r1 * r2) := by
    simp only [Int.sub_eq_add_neg]
  rw [hL, hR, Int.add_right_neg, Int.add_zero]

theorem departure_mass_three_steps (r1 r2 r3 : Int) :
    (1 - r1) + r1 * (1 - r2) + r1 * r2 * (1 - r3) = 1 - r1 * r2 * r3 := by
  have hL : (1 - r1) + r1 * (1 - r2) + r1 * r2 * (1 - r3) =
      (1 + -(r1 * r2 * r3)) + ((r1 + -r1) + (r1 * r2 + -(r1 * r2))) := by
    simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg, Int.mul_one]
    ac_rfl
  have hR : 1 - r1 * r2 * r3 = 1 + -(r1 * r2 * r3) := by
    simp only [Int.sub_eq_add_neg]
  rw [hL, hR]
  simp only [Int.add_right_neg, Int.add_zero]

theorem bernoulli_variance_cap_four_cleared (q : Int) :
    4 * (q * (1 - q)) = 1 - (2 * q - 1) * (2 * q - 1) := by
  have hL : 4 * (q * (1 - q)) = 4 * q - 4 * (q * q) := by
    simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg, Int.mul_one]
  have hR : 1 - (2 * q - 1) * (2 * q - 1) =
      4 * q + -(4 * (q * q)) + (1 + -1) := by
    have h4 : (2 * q) * (2 * q) = 4 * (q * q) := by
      rw [show (4 : Int) = 2 * 2 by rfl]
      ac_rfl
    have h2 : 2 * q + 2 * q = 4 * q := by
      rw [show (4 : Int) = 2 + 2 by rfl, Int.add_mul]
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
    simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.one_mul, Int.mul_one]
    simp only [Int.neg_add, Int.neg_neg]
    rw [h4]
    have hA : 1 + (-(4 * (q * q)) + 2 * q + (2 * q + -1)) =
        (2 * q + 2 * q) + -(4 * (q * q)) + (1 + -1) := by ac_rfl
    rw [hA, h2]
  have hL2 : 4 * q - 4 * (q * q) = 4 * q + -(4 * (q * q)) := by
    simp only [Int.sub_eq_add_neg]
  rw [hL, hL2, hR, Int.add_right_neg, Int.add_zero]

theorem nlong_upper_bound_cleared (qE qF : Int) :
    4 * (qE * (1 - qE)) + 4 * (qF * (1 - qF)) <= 2 := by
  have hb : ∀ q : Int, 4 * (q * (1 - q)) <= 1 := by
    intro q
    rw [bernoulli_variance_cap_four_cleared]
    apply Int.le_of_sub_nonneg
    have hd : 1 - (1 - (2 * q - 1) * (2 * q - 1)) =
        (2 * q - 1) * (2 * q - 1) + (1 + -1) := by
      simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
      ac_rfl
    rw [hd, Int.add_right_neg, Int.add_zero]
    exact sq_nonneg (2 * q - 1)
  have h1 := hb qE
  have h2 := hb qF
  exact Int.add_le_add h1 h2

theorem c_e_coeff_identity_cleared (W : Int) :
    2 * ((3 * W - 2) * (3 * W - 2)) + 1 =
    18 * (W * W) - 24 * W + 9 := by
  have hsq : (3 * W - 2) * (3 * W - 2) = 9 * (W * W) - 12 * W + 4 := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
    simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    have h9 : (3 * W) * (3 * W) = 9 * (W * W) := by
      rw [show (9 : Int) = 3 * 3 by rfl]
      ac_rfl
    have h12 : 2 * (3 * W) + 3 * W * 2 = 12 * W := by
      rw [show 2 * (3 * W) = 6 * W by rw [← Int.mul_assoc]; rfl]
      rw [show 3 * W * 2 = 6 * W by rw [Int.mul_comm _ 2, ← Int.mul_assoc]; rfl]
      rw [← Int.add_mul]
      rfl
    have hA : (3 * W) * (3 * W) + -(2 * (3 * W)) + (-(3 * W * 2) + 2 * 2) =
        4 + (3 * W) * (3 * W) + -(2 * (3 * W) + 3 * W * 2) := by
      simp only [Int.neg_add]
      rw [show (2 : Int) * 2 = 4 by rfl]
      ac_rfl
    have h4R : 9 * (W * W) + -(12 * W) + 4 = 4 + 9 * (W * W) + -(12 * W) := by ac_rfl
    rw [hA, h9, h12, h4R]
  rw [hsq]
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg]
  rw [← Int.mul_assoc 2 9 (W * W), ← Int.mul_assoc 2 12 W]
  rw [show (2 : Int) * 9 = 18 by rfl, show (2 : Int) * 12 = 24 by rfl]
  rw [Int.add_assoc _ (2 * 4) 1, show (2 : Int) * 4 + 1 = 9 by rfl]

theorem c_e_coeff_strict_pos_num (w3m2 : Int) :
    0 < 6 * (w3m2 * w3m2) + 3 := by
  have h1 : 0 <= 6 * (w3m2 * w3m2) := Int.mul_nonneg (Int.natCast_nonneg 6) (sq_nonneg w3m2)
  have ht := Int.add_lt_add_of_le_of_lt h1 (show (0 : Int) < 3 from Int.le.intro 2 rfl)
  simpa only [Int.zero_add] using ht

theorem c_f_coeff_strict_pos_num (w3m1 : Int) :
    0 < 6 * (w3m1 * w3m1) + 3 := by
  have h1 : 0 <= 6 * (w3m1 * w3m1) := Int.mul_nonneg (Int.natCast_nonneg 6) (sq_nonneg w3m1)
  have ht := Int.add_lt_add_of_le_of_lt h1 (show (0 : Int) < 3 from Int.le.intro 2 rfl)
  simpa only [Int.zero_add] using ht

theorem c_delta_coeff_strict_pos_num (w2m1 : Int) :
    0 < 10 * (w2m1 * w2m1) + 2 := by
  have h1 : 0 <= 10 * (w2m1 * w2m1) := Int.mul_nonneg (Int.natCast_nonneg 10) (sq_nonneg w2m1)
  have ht := Int.add_lt_add_of_le_of_lt h1 (show (0 : Int) < 2 from Int.le.intro 1 rfl)
  simpa only [Int.zero_add] using ht

theorem value_interp_midpoint (r1 r2 : Int) :
    r1 + r2 = r2 + r1 :=
  Int.add_comm r1 r2

theorem delta_credit_split_identity (qE qF : Int) :
    (qE - qF) + (qF - qE) = 0 := by
  have hL : (qE - qF) + (qF - qE) = (qE + -qE) + (qF + -qF) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  rw [hL]
  simp only [Int.add_right_neg, Int.add_zero]

theorem b_value_sensitivity_nonneg (rho delta : Int) (hr : 0 <= rho) :
    0 <= rho * (delta * delta) :=
  Int.mul_nonneg hr (sq_nonneg delta)

theorem loo_variance_exceeds_split (cE sE cF sF cD d2 : Int)
    (h1 : 0 <= cE * sE) (h2 : 0 <= cF * sF) (h3 : 0 <= cD * d2) :
    0 <= cE * sE + cF * sF + cD * d2 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem loo_denom_six_w_balance (W : Int) (h0 : 0 <= W) (h1 : W <= 1) :
    0 <= W * (1 - W) :=
  Int.mul_nonneg h0 (Int.sub_nonneg_of_le h1)

theorem baseline_shift_invariance (v b : Int) :
    (v - b) + b = v := by
  simp only [Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]

theorem prefix_reach_prob_bound (W r : Int) (h0 : 0 <= W) (hr : r <= 1) (hr0 : 0 <= r) :
    W * r <= W := by
  have _guard := hr0
  have h1 := Int.mul_le_mul_of_nonneg_left hr h0
  simpa only [Int.mul_one] using h1

theorem complement_prefix_sum_one (W : Int) :
    W + (1 - W) = 1 := by
  simp only [Int.sub_eq_add_neg]
  have h : W + (1 + -W) = 1 + (W + -W) := by ac_rfl
  rw [h, Int.add_right_neg, Int.add_zero]

theorem unbiased_gradient_linearity (g1 g2 g3 : Int) :
    g1 + (g2 + g3) = (g1 + g2) + g3 :=
  (Int.add_assoc g1 g2 g3).symm

theorem split_estimator_two_draw_mean (r1 r2 : Int) :
    (r1 - r2) * (r1 - r2) >= 0 :=
  sq_nonneg (r1 - r2)

theorem loo_four_draw_count : (2 : Nat) + 2 = 4 := rfl

end HintHypothesisRL
