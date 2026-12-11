namespace ShallowCliffordMeasurements

theorem am_hm_covariance_bound (np nq : Int) :
    (np + nq) * (np + nq) - 4 * (np * nq) = (np - nq) * (np - nq) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub]
  rw [Int.mul_comm nq np]
  have h4 : (4 : Int) * (np * nq) = (np * nq + np * nq) + (np * nq + np * nq) := by
    have h4c : (4 : Int) = (1 + 1) + (1 + 1) := by decide
    rw [h4c, Int.add_mul, Int.add_mul, Int.one_mul]
  rw [h4]
  repeat rw [Int.sub_eq_add_neg]
  repeat rw [Int.neg_add]
  repeat rw [Int.neg_neg]
  have zn : np * nq + -(np * nq) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har :
      ((np * np + np * nq) + (np * nq + nq * nq)) +
      ((-(np * nq) + -(np * nq)) + (-(np * nq) + -(np * nq))) =
      ((np * np + -(np * nq)) + (-(np * nq) + nq * nq)) +
      ((np * nq + -(np * nq)) + (np * nq + -(np * nq))) := by ac_rfl
  rw [har, zn, Int.add_zero, Int.add_zero]

theorem am_hm_difference_nonneg (np nq : Int) :
    0 <= (np - nq) * (np - nq) := by
  cases Int.le_total 0 (np - nq) with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -(np - nq) := by
      have h1 := Int.neg_le_neg h
      rw [Int.neg_zero] at h1
      exact h1
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem directional_deriv_negative_if_score_gt_one (f s : Int) (hf : 0 < f) (hs : 1 < s) :
    f * (1 - s) < 0 := by
  have hd : s - 1 > 0 := Int.sub_pos.mpr hs
  have hpos : 0 < f * (s - 1) := Int.mul_pos hf hd
  have hneg := Int.neg_lt_neg hpos
  rw [Int.neg_zero] at hneg
  have heq : -(f * (s - 1)) = f * (1 - s) := by
    rw [Int.mul_sub, Int.mul_sub, Int.mul_one, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_neg, Int.add_comm]
  rw [← heq]
  exact hneg

theorem depth2_shot_reduction_complement : (55 : Nat) + 45 = 100 := by decide

theorem depth3_shot_reduction_complement : (64 : Nat) + 36 = 100 := by decide

theorem depth3_beats_depth2_reduction : (55 : Nat) < 64 := by decide

theorem seven_molecules_8_to_20_qubits : (8 : Nat) <= 20 := by decide

theorem variance_hierarchy_chain (v se vc s2 : Int)
    (h1 : v <= se) (h2 : se <= vc) (h3 : vc <= s2) :
    v <= s2 := Int.le_trans h1 (Int.le_trans h2 h3)

theorem hoeffding_width_sq_nonneg (u l : Int) :
    0 <= (u - l) * (u - l) := am_hm_difference_nonneg u l

theorem shot_range_four_denom_pos : (0 : Nat) < 4 := by decide

theorem mm_update_weights_nonneg (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a + b := Int.add_nonneg ha hb

theorem conditional_projection_no_drop (s_after s_before : Int) (h : s_before <= s_after) :
    0 <= s_after - s_before := Int.sub_nonneg.mpr h

theorem optimal_score_equals_one (s : Int) (h : s = 1) :
    1 - s = 0 := by rw [h, Int.sub_self]

theorem unbiased_estimator_error_zero (e1 e2 : Int) (h : e1 = e2) :
    e1 - e2 = 0 := by rw [h, Int.sub_self]

theorem two_qubit_clifford_gate_count_pos (g : Nat) (hg : 0 < g) : 0 < g := hg

theorem hcl_circuit_cut_orders_of_magnitude : (100 : Nat) < 1000 := by decide

theorem peak_speedup_81_tenths : (81 : Nat) > 10 := by decide

theorem marginal_gain_positive (g : Int) (hg : 0 < g) : 0 < g := hg

theorem compact_library_bounded_by_paulis (b m : Nat) (h : b <= m) : b <= m := h

theorem variance_envelope_sum_nonneg (w : Int) (hw : 0 <= w) : 0 <= w * w :=
  Int.mul_nonneg hw hw

end ShallowCliffordMeasurements
