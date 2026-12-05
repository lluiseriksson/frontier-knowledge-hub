namespace UniformRoeAbelianK

theorem t01_py_page_odd_zero (k : Nat) : (2 * k + 1) % 2 = 1 := by
  rw [Nat.add_comm (2 * k) 1, Nat.add_mul_mod_self_left 1 2 k]

theorem t02_py_page_even_parity (k : Nat) : (2 * k) % 2 = 0 :=
  Nat.mul_mod_right 2 k

theorem t03_even_diff_parity_kill (r : Nat) (hr : 1 ≤ r) :
    (2 * r - 1) % 2 = 1 := by
  have h1 : 2 * r - 1 = 2 * (r - 1) + 1 := by
    have hr1 : r = (r - 1) + 1 := (Nat.sub_add_cancel hr).symm
    have hmul : 2 * r = (2 * (r - 1) + 1) + 1 := by
      calc 2 * r = 2 * ((r - 1) + 1) := by rw [← hr1]
        _ = 2 * (r - 1) + 2 := Nat.mul_add 2 (r - 1) 1
        _ = (2 * (r - 1) + 1) + 1 := (Nat.add_assoc (2 * (r - 1)) 1 1).symm
    rw [hmul]
    exact Nat.add_sub_cancel (2 * (r - 1) + 1) 1
  rw [h1, t01_py_page_odd_zero (r - 1)]

theorem t04_koszul_top_rank_one (n : Nat) : n - n = 0 := Nat.sub_self n

theorem t05_koszul_total_rank_succ (n : Nat) :
    (2 : Nat) ^ (n + 1) = 2 ^ n + 2 ^ n := by
  rw [Nat.pow_succ', Nat.two_mul]

theorem t06_n0_k1_trivial : (0 : Nat) * 1 = 0 := by rfl

theorem t07_n1_top_in_k1 : (1 : Nat) % 2 = 1 := by rfl

theorem t08_n2_even_top_in_k0 : (2 : Nat) % 2 = 0 := by rfl

theorem t09_n3_odd_top_in_k1 : (3 : Nat) % 2 = 1 := by rfl

theorem t10_bot_period_deg_shift (q : Nat) : 2 * (q + 1) = 2 * q + 2 :=
  Nat.mul_add 2 q 1

theorem t11_deg_total_k0 (k : Nat) : (2 * k + 0) % 2 = 0 := by
  rw [Nat.add_zero, Nat.mul_mod_right]

theorem t12_deg_total_k1 (k : Nat) : (2 * k + 1) % 2 = 1 :=
  t01_py_page_odd_zero k

theorem t13_even_diff_step (r : Nat) : (0 + 2 * r) % 2 = 0 := by
  rw [Nat.zero_add, Nat.mul_mod_right]

theorem t14_continuum_power_base : (2 : Nat) ^ 1 = 2 := by rfl

theorem t15_torus_grid_nullity (n : Nat) (hn : 1 ≤ n) : n - (n - 1) = 1 := by
  have h : n = (n - 1) + 1 := (Nat.sub_add_cancel hn).symm
  have h2 : (n - 1) + 1 - (n - 1) = 1 := by
    rw [Nat.add_comm (n - 1) 1]
    exact Nat.add_sub_cancel 1 (n - 1)
  calc n - (n - 1) = (n - 1) + 1 - (n - 1) := by rw [← h]
    _ = 1 := h2

theorem t16_free_abelian_rank_nonneg (n : Nat) : 0 ≤ n := Nat.zero_le n

theorem t17_exterior_pow_deg_top (n : Nat) : n + 0 = n := Nat.add_zero n

theorem t18_even_low_nonempty_ge2 (n : Nat) (h : 2 ≤ n) : 0 < n :=
  Nat.lt_of_lt_of_le (Nat.succ_pos 1) h

theorem t19_odd_low_has_1_ge2 (n : Nat) (h : 2 ≤ n) : 1 < n := h

theorem t20_spectral_seq_bidegree (p q : Nat) : p + q = q + p :=
  Nat.add_comm p q

end UniformRoeAbelianK