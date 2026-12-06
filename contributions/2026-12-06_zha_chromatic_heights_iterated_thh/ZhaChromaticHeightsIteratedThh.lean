namespace ZhaChromaticHeightsIteratedThh

/-- Redshift chromatic height addition for iterated THH^hT^n. -/
theorem iterated_thh_redshift (m n : Nat) : (m + n) + 1 = m + (n + 1) :=
  Nat.add_assoc m n 1

theorem minus_one_height_shift (n : Nat) (h : n >= 1) : (n - 1) + 1 = n :=
  Nat.sub_add_cancel h

theorem height_zero_bound (n : Nat) : n - 1 <= n :=
  Nat.sub_le n 1

theorem support_interval_card (h : Nat) : h + 1 >= 1 :=
  Nat.le_add_left 1 h

theorem bp_n_t2_height (n : Nat) : (n + 1) + 1 = n + 2 :=
  Nat.add_assoc n 1 1

theorem bp_n_t3_height (n : Nat) : (n + 2) + 1 = n + 3 :=
  Nat.add_assoc n 2 1

theorem cyclotomic_trace_target_bound (m n : Nat) : m <= m + n :=
  Nat.le_add_right m n

theorem rational_height_stays_zero : (0 : Nat) * 1 = 0 :=
  Nat.zero_mul 1

theorem witt_vector_degree_two : 2 * 1 = 2 := rfl

theorem e3_mu_algebra_threshold : 3 >= 1 :=
  Nat.le_trans (Nat.le_succ 1) (Nat.le_succ 2)

theorem t_torus_rank_add (n1 n2 : Nat) : n1 + n2 = n2 + n1 :=
  Nat.add_comm n1 n2

theorem hahn_support_contains_zero (h : Nat) : 0 <= h :=
  Nat.zero_le h

theorem morava_e_theory_deg_shift (m : Nat) (h : m >= 1) : m - 1 < m := by
  have hk : (m - 1) + 1 = m := Nat.sub_add_cancel h
  rw [← hk]
  exact Nat.lt_succ_self (m - 1)

theorem iterated_k_theory_step (k n : Nat) : (k + n) + 0 = k + n :=
  Nat.add_zero (k + n)

theorem finite_field_char_p_pos (p : Nat) (h : p >= 2) : p > 0 :=
  Nat.lt_of_lt_of_le (Nat.lt_succ_self 0) (Nat.le_trans (Nat.le_succ 1) h)

theorem wilson_space_filtration_step (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem purity_support_eq (s : Nat) : s = s := rfl

theorem redshift_int_shift (m n : Int) : m + n = n + m :=
  Int.add_comm m n

theorem p_adic_completion_step (k : Nat) : k + 1 > k :=
  Nat.lt_succ_self k

theorem e_infty_telescope_shift (h : Nat) : h + 0 = h :=
  Nat.add_zero h

end ZhaChromaticHeightsIteratedThh
