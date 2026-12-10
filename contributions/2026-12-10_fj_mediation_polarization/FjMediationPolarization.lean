namespace FjMediationPolarization

theorem polarization_decomp_two (z1 z2 : Int) :
    (2 * z1 - (z1 + z2)) * (2 * z1 - (z1 + z2)) +
    (2 * z2 - (z1 + z2)) * (2 * z2 - (z1 + z2)) +
    2 * ((z1 + z2) * (z1 + z2)) =
      4 * (z1 * z1 + z2 * z2) := by
  have h1 : 2 * z1 - (z1 + z2) = z1 - z2 := by
    rw [Int.two_mul, Int.sub_eq_add_neg, Int.neg_add]
    have e : z1 + z1 + (-z1 + -z2) = (z1 + -z2) + (z1 + -z1) := by ac_rfl
    rw [e, Int.add_right_neg, Int.add_zero, Int.sub_eq_add_neg]
  have h2 : 2 * z2 - (z1 + z2) = -(z1 - z2) := by
    rw [Int.two_mul, Int.sub_eq_add_neg, Int.neg_add, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    have e : z2 + z2 + (-z1 + -z2) = (-z1 + z2) + (z2 + -z2) := by ac_rfl
    rw [e, Int.add_right_neg, Int.add_zero, Int.add_comm]
  rw [h1, h2, Int.neg_mul, Int.mul_neg, Int.neg_neg]
  have s1 : (z1 - z2) * (z1 - z2) = z1 * z1 + z2 * z2 + -(2 * z1 * z2) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
    simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    have e : z2 * z1 = z1 * z2 := Int.mul_comm z2 z1
    have e2 : -(z1 * z2) + -(z1 * z2) = -(2 * z1 * z2) := by
      rw [← Int.neg_add, ← Int.two_mul]
      ac_rfl
    rw [e]
    have e3 : (z1 * z1 + -(z1 * z2)) + (-(z1 * z2) + z2 * z2) =
        z1 * z1 + z2 * z2 + (-(z1 * z2) + -(z1 * z2)) := by ac_rfl
    rw [e3, e2]
  have s2 : (z1 + z2) * (z1 + z2) = z1 * z1 + z2 * z2 + 2 * z1 * z2 := by
    simp only [Int.add_mul, Int.mul_add]
    have e : z2 * z1 = z1 * z2 := Int.mul_comm z2 z1
    rw [e]
    have e3 : z1 * z1 + z1 * z2 + (z1 * z2 + z2 * z2) =
        z1 * z1 + z2 * z2 + (z1 * z2 + z1 * z2) := by ac_rfl
    rw [e3, ← Int.two_mul]
    ac_rfl
  rw [s1, s2, Int.mul_add, Int.mul_add, Int.mul_add,
      ← Int.mul_assoc 2 z1 z1, ← Int.mul_assoc 2 z2 z2, Int.two_mul (2 * z1 * z2)]
  have comb : (z1 * z1 + z2 * z2 + -(2 * z1 * z2)) + (z1 * z1 + z2 * z2 + -(2 * z1 * z2)) +
      (2 * z1 * z1 + 2 * z2 * z2 + (2 * z1 * z2 + 2 * z1 * z2)) =
      (4 * z1 * z1 + 4 * z2 * z2) + (2 * z1 * z2 + -(2 * z1 * z2)) + (2 * z1 * z2 + -(2 * z1 * z2)) := by
    have c1 : z1 * z1 + z1 * z1 + 2 * z1 * z1 = 4 * z1 * z1 := by
      rw [show (4 : Int) = 1 + 1 + 2 by rfl]
      simp only [Int.add_mul, Int.one_mul, Int.mul_assoc]
    have c2 : z2 * z2 + z2 * z2 + 2 * z2 * z2 = 4 * z2 * z2 := by
      rw [show (4 : Int) = 1 + 1 + 2 by rfl]
      simp only [Int.add_mul, Int.one_mul, Int.mul_assoc]
    rw [← c1, ← c2]
    ac_rfl
  rw [comb, Int.add_right_neg, Int.add_zero, Int.add_zero,
      Int.mul_assoc 4 z1 z1, Int.mul_assoc 4 z2 z2]

theorem disagreement_edge_sym (w z1 z2 : Int) :
    w * ((z1 - z2) * (z1 - z2)) = w * ((z2 - z1) * (z2 - z1)) := by
  have he : z1 - z2 = -(z2 - z1) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    exact Int.add_comm z1 (-z2)
  have sq : (-(z2 - z1)) * (-(z2 - z1)) = (z2 - z1) * (z2 - z1) := by
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [he, sq]

theorem disagreement_nonneg (w z1 z2 : Int) (hw : 0 <= w) :
    0 <= w * ((z1 - z2) * (z1 - z2)) := by
  have sq : 0 <= (z1 - z2) * (z1 - z2) := by
    match Int.le_total 0 (z1 - z2) with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn : 0 <= -(z1 - z2) := by
        have ht := Int.add_le_add_right h (-(z1 - z2))
        rw [Int.zero_add, Int.add_right_neg] at ht
        exact ht
      have hs : (-(z1 - z2)) * (-(z1 - z2)) = (z1 - z2) * (z1 - z2) := by
        rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [← hs]
      exact Int.mul_nonneg hn hn
  exact Int.mul_nonneg hw sq

theorem fj_pd_total_sum (pi eta : Int)
    (hp : 0 <= pi) (he : 0 <= eta) :
    0 <= pi + eta :=
  Int.add_nonneg hp he

theorem clamp_range_bounds (x : Int) (h0 : -1 <= x) (h1 : x <= 1) :
    -1 <= x ∧ x <= 1 :=
  ⟨h0, h1⟩

theorem contraction_iter_monotone (b d1 d2 : Int)
    (hb : 0 <= b) (hd : d1 <= d2) :
    b * d1 <= b * d2 :=
  Int.mul_le_mul_of_nonneg_left hd hb

theorem fixed_point_residual_zero (z g : Int) (h : z = g) :
    z - g = 0 := by
  rw [h, Int.sub_self]

theorem stubbornness_complement (lam : Int) :
    (1 - lam) + lam = 1 :=
  Int.sub_add_cancel 1 lam

theorem non_supermodular_gap_witness : (-74295 : Int) < 0 := by
  have ht := Int.add_lt_add_right (Int.le.intro 74294 rfl : (0 : Int) < 74295) (-74295)
  rw [Int.zero_add, Int.add_right_neg] at ht
  exact ht

theorem opinion_interval_width : (1 : Int) - (-1) = 2 := rfl

theorem consensus_zero_disagreement (z : Int) :
    (z - z) * (z - z) = 0 := by
  rw [Int.sub_self, Int.mul_zero]

theorem mean_opinion_shift_inv (z1 z2 c : Int) :
    (z1 + c) - (z2 + c) = z1 - z2 := by
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have e : z1 + c + (-z2 + -c) = (z1 + -z2) + (c + -c) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero]

theorem stochastic_row_sum_one (p1 p2 : Int) (h : p1 + p2 = 1) :
    1 - p1 = p2 := by
  rw [← h, Int.add_comm, Int.add_sub_cancel]

theorem polarization_plus_mean_ge_var (varZ nZ2 : Int)
    (hv : 0 <= varZ) (hn : 0 <= nZ2) :
    varZ <= varZ + nZ2 := by
  have _gv := hv
  have ht := Int.add_le_add_left hn varZ
  rw [Int.add_zero] at ht
  exact ht

theorem deactivation_edge_slack (e budget : Int) (h : e <= budget) :
    0 <= budget - e :=
  Int.sub_nonneg_of_le h

theorem spectral_radius_strict_gap (rho : Int) (h : rho < 1) :
    0 < 1 - rho :=
  Int.sub_pos_of_lt h

theorem symmetric_interaction_weights (w12 w21 : Int) (h : w12 = w21) :
    w12 - w21 = 0 := by
  rw [h, Int.sub_self]

theorem alpha_mediation_ge_one (a : Int) (ha : 1 <= a) :
    0 < a :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) ha

theorem lcm_demo_window_product : (2048 : Nat) * 5929 = 12142592 := rfl

theorem zero_polarization_neutral : (0 : Int) * 0 + 0 = 0 := rfl

end FjMediationPolarization
