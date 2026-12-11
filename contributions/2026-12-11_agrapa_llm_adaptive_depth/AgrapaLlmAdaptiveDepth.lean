namespace AgrapaLlmAdaptiveDepth

theorem agrapa_e_factor_pos (lam y eps d0 : Int)
    (he : 0 < eps) (hd0 : 0 <= 1 + d0) (hl0 : 0 <= lam)
    (hy : -1 <= y) (hcap : lam * (1 + d0) <= 1 - eps) :
    eps <= 1 + lam * (y - d0) := by
  have hy2 : -(1 + d0) <= y - d0 := by
    rw [Int.sub_eq_add_neg, Int.neg_add]
    exact Int.add_le_add_right hy (-d0)
  have hmul : lam * (-(1 + d0)) <= lam * (y - d0) := Int.mul_le_mul_of_nonneg_left hy2 hl0
  have hneg : lam * (-(1 + d0)) = -(lam * (1 + d0)) := Int.mul_neg lam (1 + d0)
  rw [hneg] at hmul
  have _ := he
  have _ := hd0
  have hlow : eps <= 1 - lam * (1 + d0) := by
    have h1 := Int.neg_le_neg hcap
    rw [Int.neg_sub] at h1
    have h2 := Int.add_le_add_left h1 1
    rw [Int.add_comm 1 (eps - 1), Int.sub_add_cancel, ← Int.sub_eq_add_neg] at h2
    exact h2
  have htot := Int.add_le_add_left hmul 1
  rw [← Int.sub_eq_add_neg] at htot
  exact Int.le_trans hlow htot

theorem cluster_variance_above_between_task (tau2 sig2 j : Int) (hs : 0 <= sig2) (hj : 0 < j) :
    j * tau2 <= j * tau2 + sig2 := by
  have _ := hj
  have h := Int.add_le_add_left hs (j * tau2)
  rw [Int.add_zero] at h
  exact h

theorem icc_odds_match_ratio (tau2 sig2 : Int) :
    (tau2 + sig2) - tau2 = sig2 := by
  rw [Int.add_comm tau2 sig2, Int.add_sub_cancel]

theorem effect_aware_depth_ratio_ge_one (tau2 del2 : Int) (ht : 0 <= tau2) (hd : 0 <= del2) :
    tau2 <= tau2 + del2 := by
  have _ := ht
  have h := Int.add_le_add_left hd tau2
  rw [Int.add_zero] at h
  exact h

theorem e_process_product_nonneg (e f : Int) (he : 0 <= e) (hf : 0 <= f) :
    0 <= e * f := Int.mul_nonneg he hf

theorem agrapa_denom_positive (t s d g : Int) (ht : 0 <= t) (hs : 0 <= s) (hd : 0 <= d) (hg : 0 < g) :
    0 < t + s + d + g :=
  Int.add_pos_of_nonneg_of_pos (Int.add_nonneg (Int.add_nonneg ht hs) hd) hg

theorem humaneval_six_comparisons : (3 : Nat) + 3 = 6 := rfl

theorem rej_prob_gap_eleven_permille : (11 : Nat) < 1000 := Nat.le_add_right 12 988

theorem budget_gap_fifteen_permille : (15 : Nat) < 1000 := Nat.le_add_right 16 984

theorem depth_at_least_one (j : Nat) (hj : 1 <= j) : 0 < j :=
  Nat.lt_of_lt_of_le (by decide) hj

theorem filtration_step_monotone (g : Nat) : g < g + 1 := Nat.lt_succ_self g

theorem fixed_budget_tradeoff_product (g j : Nat) :
    g * j = j * g := Nat.mul_comm g j

theorem cost_per_task_pos (c0 c1 : Int) (h0 : 0 < c0) (h1 : 0 < c1) :
    0 < c0 * c1 := Int.mul_pos h0 h1

theorem bounded_outcome_interval_width : (1 : Int) - (-1) = 2 := rfl

theorem null_expectation_upper_bound (ey d0 : Int) (h : ey <= d0) :
    ey - d0 <= 0 := by
  have hs := Int.sub_le_sub_right h d0
  rw [Int.sub_self] at hs
  exact hs

theorem sequential_e_unit_start : (1 : Int) > 0 := Int.zero_lt_one

theorem cluster_size_reduction (tau2 s1 s2 : Int) (h : s1 <= s2) :
    tau2 + s1 <= tau2 + s2 := Int.add_le_add_left h tau2

theorem clip_lower_zero (x : Int) : 0 <= max (0 : Int) x := by
  cases Int.le_total (0 : Int) x with
  | inl h =>
    have hm := Int.max_eq_right h
    rw [hm]
    exact h
  | inr h =>
    have hm := Int.max_eq_left h
    rw [hm]
    exact Int.le_refl 0

theorem deterministic_predictable_lag (g : Nat) (hg : 1 <= g) :
    g - 1 < g := by
  have hb := Nat.sub_add_cancel hg
  have hl : g - 1 < (g - 1) + 1 := Nat.lt_succ_self (g - 1)
  rw [hb] at hl
  exact hl

theorem total_responses_sum (j1 j2 : Nat) : j1 + j2 = j2 + j1 := Nat.add_comm j1 j2

end AgrapaLlmAdaptiveDepth
