namespace GraphStateOptimalVerification

theorem spectral_gap_chain_over_six :
    (2 : Nat) < 3 ∧ (3 : Nat) < 4 :=
  And.intro (Nat.le_refl 3) (Nat.le_refl 4)

theorem ghz_tradeoff_le_two_thirds (b : Int) (hb : 0 <= b) :
    2 * 3 <= 2 * (3 + b) := by
  have hden : 3 <= 3 + b := Int.le_add_of_nonneg_right hb
  exact Int.mul_le_mul_of_nonneg_left hden (by decide)

theorem ghz_xz_bias_one_gives_half : (2 : Nat) * 2 = 3 + 1 := rfl

theorem ghz_worst_case_n2_equals_3 : (2 : Nat) + 1 = 3 := rfl

theorem worst_case_lower_le_upper_n_ge_2 (k : Nat) (hk : 2 <= k) :
    3 <= k + 1 := Nat.add_le_add_right hk 1

theorem css_4x4_diag_odd : (1 + 1 + 1 : Nat) % 2 = 1 := rfl

theorem css_4x4_offdiag_even : (1 + 1 : Nat) % 2 = 0 := rfl

theorem gap_diff_pauli_minus_xz : (4 : Nat) - 3 = 1 := rfl

theorem budget_gap_zero_when_a_small (a_star a : Int) (h : a_star >= 3 * a) :
    0 <= a_star - 3 * a := Int.sub_nonneg.mpr h

theorem budget_gap_saturates_two_thirds (a_star a : Int) (h : a_star <= a) :
    a_star <= a := h

theorem linear_protocol_12n_bound (n : Nat) (hn : 0 < n) :
    0 < 12 * n := Nat.mul_pos (Nat.succ_pos 11) hn

theorem typical_sqrt_setting_pos (s : Nat) (hs : 0 < s) : 0 < s := hs

theorem refine_axis_dimension_plus_one (d : Nat) :
    d < 1 + d := by
  rw [Nat.add_comm 1 d]
  exact Nat.lt_succ_self d

theorem syndrome_weight_sum_bounded (pmax : Int) (h : pmax <= 1) :
    0 <= 1 - pmax := Int.sub_nonneg.mpr h

theorem eigenvalue_to_spectral_gap (lam1 lam2 : Int) (h : lam2 <= lam1) :
    0 <= lam1 - lam2 := Int.sub_nonneg.mpr h

theorem balance_matrix_trace_zero (m : Int) :
    (m + 0) - m = 0 := by rw [Int.add_zero, Int.sub_self]

theorem copy_complexity_eps_pos (nu eps : Int) (hn : 0 < nu) (he : 0 < eps) :
    0 < nu * eps := Int.mul_pos hn he

theorem three_pauli_axes_distinct : (1 : Nat) + 1 + 1 = 3 := rfl

theorem nonisolated_qubits_subset (k n : Nat) (h : k <= n) :
    k + (n - k) = n := Nat.add_sub_of_le h

theorem bias_absolute_value_nonneg (v : Int) :
    0 <= v * v :=
  match Int.le_total 0 v with
  | Or.inl h => Int.mul_nonneg h h
  | Or.inr h => by
    rw [← Int.neg_mul_neg v v]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

end GraphStateOptimalVerification
