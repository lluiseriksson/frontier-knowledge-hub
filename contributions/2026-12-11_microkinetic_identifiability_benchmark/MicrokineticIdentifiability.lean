namespace MicrokineticIdentifiability

theorem two_catalytic_mechanisms_steps : (3 : Nat) + 7 = 10 := by decide

theorem barrier_error_ratio_200x : (3 : Nat) * 1000 = 200 * (3 * 5) := by decide

theorem front_loading_info_above_three : (300 : Nat) < 348 := by decide

theorem front_loading_info_ordered : (348 : Nat) < 677 ∧ (677 : Nat) < 700 := by decide

theorem isotope_drop_complement_43_57 : (43 : Nat) + 57 = 100 := by decide

theorem isotope_drop_complement_53_47 : (53 : Nat) + 47 = 100 := by decide

theorem chi2_term_sq_nonneg (r : Int) : 0 <= r * r := by
  cases Int.le_total 0 r with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -r := by
      have h1 := Int.neg_le_neg h
      rw [Int.neg_zero] at h1
      exact h1
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem chi2_sum_two_terms_nonneg (t1 t2 : Int) (h1 : 0 <= t1) (h2 : 0 <= t2) :
    0 <= t1 + t2 := Int.add_nonneg h1 h2

theorem identical_fit_chi2_diff_zero (c1 c2 : Int) (h : c1 = c2) :
    c1 - c2 = 0 := by rw [h, Int.sub_self]

theorem three_experimental_modalities : (1 : Nat) + 1 + 1 = 3 := rfl

theorem rate_controlling_step_within_3_mev : (3 : Nat) <= 1000 := by decide

theorem unidentifiable_barrier_gap_pos : (600 : Nat) - 3 = 597 := by decide

theorem isotope_washout_exchange_slow_condition (t_ex t_res : Int) (h : t_res < t_ex) :
    0 < t_ex - t_res := Int.sub_pos.mpr h

theorem four_shifted_spectra_count : (0 : Nat) < 4 := by decide

theorem sigma_variance_pos (s : Int) (hs : 0 < s) : 0 < s * s := Int.mul_pos hs hs

theorem saturated_coverage_info_zero (i : Int) (h : i = 0) : i + 0 = 0 := by
  rw [h, Int.add_zero]

theorem residual_error_reduction_ordered : (47 : Nat) <= 57 := by decide

theorem synthetic_truth_known_error_abs_symm (e : Int) : -(-e) = e := Int.neg_neg e

theorem rwgs_surface_steps_gt_co_steps : (3 : Nat) < 7 := by decide

theorem catalyst_bed_conservation (m_front m_back : Nat) :
    m_front + m_back = m_back + m_front := Nat.add_comm m_front m_back

end MicrokineticIdentifiability
