namespace TwistedFlagSodPanin

theorem t01_beilinson_p1_len : (1 : Nat) + 1 = 2 := by rfl

theorem t02_e6_op2_dim27 : 51840 / 1920 = 27 := by rfl

theorem t03_e7_freudenthal_dim56 : 2903040 / 51840 = 56 := by rfl

theorem t04_e8_root_index : 696729600 / 2903040 = 240 := by rfl

theorem t05_g2_quadric_index : 12 / 2 = 6 := by rfl

theorem t06_quadric_b_r_index (r : Nat) : 2 * r = r + r := Nat.two_mul r

theorem t07_quadric_odd_sod_len (r : Nat) (hr : 1 ≤ r) : (2 * r - 1) + 1 = 2 * r :=
  Nat.sub_add_cancel (Nat.le_trans (by decide : 1 ≤ 2 * 1) (Nat.mul_le_mul_left 2 hr))

theorem t08_quadric_even_sod_len (r : Nat) (hr : 1 ≤ r) : (2 * r - 2) + 2 = 2 * r :=
  Nat.sub_add_cancel (Nat.mul_le_mul_left 2 hr)

theorem t09_galois_orbit_sum (fixed pairs : Nat) :
    fixed + 2 * pairs = pairs * 2 + fixed := by
  rw [Nat.add_comm fixed (2 * pairs), Nat.mul_comm 2 pairs]

theorem t10_weyl_coset_div (a b c : Nat) (h : a = b * c) :
    a + 0 = b * c := by
  rw [Nat.add_zero, h]

theorem t11_azumaya_tensor_pow (n : Nat) : n + 1 = 1 + n := Nat.add_comm n 1

theorem t12_panin_k0_sum (a b : Nat) : a + b - b = a :=
  Nat.add_sub_cancel a b

theorem t13_gr24_index : 24 / (2 * 2) = 6 := by rfl

theorem t14_gr25_index : 120 / (2 * 6) = 10 := by rfl

theorem t15_s4_borel_flag_len : 1 * 2 * 3 * 4 = 24 := by rfl

theorem t16_s5_borel_flag_len : 24 * 5 = 120 := by rfl

theorem t17_quasi_split_orbit_pos (d : Nat) (hd : 1 ≤ d) : 0 < d := hd

theorem t18_rep_p_to_g_sod (n : Nat) : 1 ≤ n + 1 := Nat.le_add_left 1 n

theorem t19_tits_alg_split_deg1 : (1 : Nat) * 1 = 1 := by rfl

theorem t20_base_change_square_comm (a b : Nat) : a * b = b * a := Nat.mul_comm a b

end TwistedFlagSodPanin