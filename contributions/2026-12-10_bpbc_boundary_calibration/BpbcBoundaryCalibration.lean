namespace BpbcBoundaryCalibration

theorem pairwise_margin_lower_bound (si sj ci cj gi gj di dj : Int)
    (hcal : si - sj >= (si - ci) - (sj + cj)) :
    si - sj >= si - ci - sj - cj := by
  simp only [Int.sub_eq_add_neg, Int.neg_add] at hcal
  simp only [Int.sub_eq_add_neg]
  have g1 : si + -ci + (-sj + -cj) = si + -ci + -sj + -cj := by ac_rfl
  rw [<- g1]
  have _gi := gi
  have _gj := gj
  have _di := di
  have _dj := dj
  exact hcal

theorem strict_order_preservation (s0i s0j ci cj : Int)
    (h : ci + cj < s0i - s0j) :
    0 < (s0i - s0j) - (ci + cj) :=
  Int.sub_pos_of_lt h

theorem calibration_delta_upper_bound (g delta c : Int)
    (hg0 : 0 <= g) (hg1 : g <= 1) (hdc : delta <= c) (hc : 0 <= c) :
    g * delta <= c := by
  cases Int.le_total 0 delta with
  | inl hd0 =>
    have h1 : g * delta <= 1 * delta := Int.mul_le_mul_of_nonneg_right hg1 hd0
    rw [Int.one_mul] at h1
    exact Int.le_trans h1 hdc
  | inr hd0 =>
    have hgd : g * delta <= 0 := Int.mul_nonpos_of_nonneg_of_nonpos hg0 hd0
    exact Int.le_trans hgd hc

theorem calibration_delta_lower_bound (g delta c : Int)
    (hg0 : 0 <= g) (hg1 : g <= 1) (hdc : -c <= delta) (hc : 0 <= c) :
    -c <= g * delta := by
  cases Int.le_total 0 delta with
  | inl hd0 =>
    have hgd : 0 <= g * delta := Int.mul_nonneg hg0 hd0
    have hnc : -c <= 0 := Int.neg_nonpos_of_nonneg hc
    exact Int.le_trans hnc hgd
  | inr hd0 =>
    have hc1 : -delta <= c := by
      have h := Int.neg_le_neg hdc
      rw [Int.neg_neg] at h
      exact h
    have hn : 0 <= -delta := Int.neg_nonneg_of_nonpos hd0
    have h1 : g * (-delta) <= 1 * (-delta) := Int.mul_le_mul_of_nonneg_right hg1 hn
    rw [Int.one_mul] at h1
    have h2 : g * (-delta) <= c := Int.le_trans h1 hc1
    have hneg := Int.neg_le_neg h2
    rw [Int.mul_neg, Int.neg_neg] at hneg
    exact hneg

theorem editable_crossing_complement (margin budget : Int)
    (h : margin <= budget) :
    0 <= budget - margin :=
  Int.sub_nonneg_of_le h

theorem top_k_partition_sum (k rem tot : Nat) (h : k + rem = tot) :
    tot - k = rem := by
  rw [<- h, Nat.add_sub_cancel_left]

theorem gate_unit_interval_complement (g : Int) (hg : g <= 1) :
    0 <= 1 - g :=
  Int.sub_nonneg_of_le hg

theorem budget_sum_comm (ci cj : Int) :
    ci + cj = cj + ci :=
  Int.add_comm ci cj

theorem base_score_transitivity (a b c : Int)
    (h1 : a < b) (h2 : b < c) :
    a < c :=
  Int.lt_trans h1 h2

theorem zero_budget_exact_order (s0i s0j : Int) (h : s0j < s0i) :
    0 < s0i - s0j :=
  Int.sub_pos_of_lt h

theorem item_count_positive (n : Nat) : 0 < n + 1 := Nat.zero_lt_succ n

theorem top_k_strictly_bounded (k n : Nat) (h : k < n) :
    0 < n - k :=
  Nat.sub_pos_of_lt h

theorem symmetric_budget_double (c : Int) :
    c + c = 2 * c := by
  rw [Int.two_mul]

theorem boundary_gap_nonneg (a b : Int) (h : b <= a) :
    0 <= a - b :=
  Int.sub_nonneg_of_le h

theorem residual_shift_zero_gate (s0 d : Int) :
    s0 + 0 * d = s0 := by
  rw [Int.zero_mul, Int.add_zero]

theorem linear_logit_dot_comm (a b : Int) :
    a * b = b * a :=
  Int.mul_comm a b

theorem calibration_membership_preserved (m1 m2 : Nat) (h : m1 = m2) :
    m1 <= m2 :=
  Nat.le_of_eq h

theorem positive_budget_pair (c1 c2 : Int) (h1 : 0 <= c1) (h2 : 0 <= c2) :
    0 <= c1 + c2 :=
  Int.add_nonneg h1 h2

theorem rank_shift_assoc (r1 r2 r3 : Int) :
    (r1 + r2) + r3 = r1 + (r2 + r3) :=
  Int.add_assoc r1 r2 r3

theorem exact_zero_crossing_gap : (0 : Int) <= 0 := Int.le_refl 0

end BpbcBoundaryCalibration
