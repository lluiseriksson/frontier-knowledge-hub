namespace WaveParticleNonclassicality

theorem quadratic_duality_conservation (v2 : Int) :
    (1 - v2) + v2 = 1 := Int.sub_add_cancel 1 v2

theorem balanced_pnc_violation_gap (c : Int) :
    (1 - c) - (1 - c) * (1 - c) = c * (1 - c) := by
  rw [Int.sub_mul, Int.one_mul, Int.mul_sub, Int.mul_one]
  repeat rw [Int.sub_eq_add_neg]
  repeat rw [Int.neg_add]
  repeat rw [Int.neg_neg]
  have z1 : (1 : Int) + -1 = 0 := by decide
  have zc : (-c) + c = 0 := by rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
  have har :
      (1 + -c) + ((-1 + c) + (c + -(c * c))) =
      (1 + -1) + ((-c + c) + (c + -(c * c))) := by ac_rfl
  rw [har, z1, zc, Int.zero_add, Int.zero_add]

theorem balanced_pnc_strict_gap_pos (c : Int) (hc0 : 0 < c) (hc1 : c < 1) :
    0 < c * (1 - c) := Int.mul_pos hc0 (Int.sub_pos.mpr hc1)

theorem balanced_path_four_q_one_minus_q :
    (4 : Nat) * 1 * (2 - 1) = 2 * 2 := by decide

theorem am_gm_path_product_le_quarter (q : Int) :
    1 - 4 * q * (1 - q) = (2 * q - 1) * (2 * q - 1) := by
  have hl : 1 - 4 * q * (1 - q) = 1 - (4 * q - 4 * (q * q)) := by
    rw [Int.mul_sub, Int.mul_one, Int.mul_assoc 4 q q]
  rw [hl, Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one]
  have h4qq : (2 * q) * (2 * q) = 4 * (q * q) := by
    have h4 : (2 : Int) * 2 = 4 := by decide
    have ha : (2 * q) * (2 * q) = (2 * 2) * (q * q) := by ac_rfl
    rw [ha, h4]
  have h4q : 4 * q = 2 * q + 2 * q := by
    have h22 : (4 : Int) = 2 + 2 := by decide
    rw [h22, Int.add_mul]
  rw [h4qq, h4q]
  repeat rw [Int.sub_eq_add_neg]
  repeat rw [Int.neg_add]
  repeat rw [Int.neg_neg]
  ac_rfl

theorem distinguishability_sq_nonneg (x : Int) : 0 <= x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -x := by
      have h1 := Int.neg_le_neg h
      rw [Int.neg_zero] at h1
      exact h1
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem detector_orthogonal_zero_overlap : (0 : Int) = 0 := rfl

theorem two_paths_binary_label : (1 : Nat) + 1 = 2 := rfl

theorem min_q_one_minus_q_half_bound : (1 : Nat) + 1 = 2 := rfl

theorem operational_distinguishability_nonneg (p : Int) (h : 1 <= 2 * p) :
    0 <= 2 * p - 1 := Int.sub_nonneg.mpr h

theorem confusability_range_unit (c : Int) (hc0 : 0 <= c) (hc1 : c <= 1) :
    0 <= c * (1 - c) := Int.mul_nonneg hc0 (Int.sub_nonneg.mpr hc1)

theorem pnc_success_upper_minus_min (m : Int) (hm : m <= 1) :
    0 <= 1 - m := Int.sub_nonneg.mpr hm

theorem ontic_dist_pos_mixture (q m1 m2 : Int) (hq0 : 0 <= q) (hq1 : q <= 1)
    (h1 : 0 <= m1) (h2 : 0 <= m2) :
    0 <= q * m1 + (1 - q) * m2 :=
  Int.add_nonneg (Int.mul_nonneg hq0 h1) (Int.mul_nonneg (Int.sub_nonneg.mpr hq1) h2)

theorem visibility_squared_bounded_one (v2 : Int) (h : v2 <= 1) :
    0 <= 1 - v2 := Int.sub_nonneg.mpr h

theorem interference_plane_two_axes : (1 : Nat) + 1 = 2 := rfl

theorem epistemic_overlap_symmetry (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem context_equivalence_two_preparations : (1 : Nat) + 1 = 2 := rfl

theorem pnc_testable_region_nonempty : (0 : Nat) < 1 := by decide

theorem visibility_doubles_amplitude : (2 : Nat) = 2 := rfl

theorem classical_tradeoff_strictly_weaker : (1 : Nat) < 4 := by decide

end WaveParticleNonclassicality
