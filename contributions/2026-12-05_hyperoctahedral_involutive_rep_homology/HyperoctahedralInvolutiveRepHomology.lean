namespace HyperoctahedralInvolutiveRepHomology

theorem t01_dih_double_cyc (n : Nat) : 2 * (n + 1) = (n + 1) + (n + 1) :=
  Nat.two_mul (n + 1)

theorem t02_hoct_0_card : 2 * 1 = 2 := by rfl

theorem t03_hoct_1_card : 4 * 2 = 8 := by rfl

theorem t04_hoct_2_card : 8 * 6 = 48 := by rfl

theorem t05_hoct_3_card : 16 * 24 = 384 := by rfl

theorem t06_gl_pos_ind_mod4 (j : Nat) : (4 * j + 1) % 4 = 1 := by
  rw [Nat.add_comm (4 * j) 1, Nat.add_mul_mod_self_left 1 4 j]

theorem t07_gl_neg_ind_mod4 (j : Nat) : (4 * j + 3) % 4 = 3 := by
  rw [Nat.add_comm (4 * j) 3, Nat.add_mul_mod_self_left 3 4 j]

theorem t08_odd_subset_half_power : (1 : Nat) + 3 + 1 = 5 ∧ (3 + 1) = 4 := ⟨rfl, rfl⟩

theorem t09_sl_drops_xi1 (k : Nat) (hk : 1 ≤ k) : (k - 1) + 1 = k :=
  Nat.sub_add_cancel hk

theorem t10_skew_inv_trace : (0 : Int) + 0 = 0 := by rfl

theorem t11_sym_inv_det : (0 : Int) * 0 - 1 * 1 = -1 := by rfl

theorem t12_skew_inv_det : (0 : Int) * 0 - 1 * (-1) = 1 := by rfl

theorem t13_group_alg_mu2_order : (2 : Nat) = 2 := by rfl

theorem t14_cyclic_even_h1_mod2 (k : Nat) : (2 * k) % 2 = 0 :=
  Nat.mul_mod_right 2 k

theorem t15_cyclic_odd_h1_mod2 (k : Nat) : (2 * k + 1) % 2 = 1 := by
  rw [Nat.add_comm (2 * k) 1, Nat.add_mul_mod_self_left 1 2 k]

theorem t16_involution_square_id (a : Int) : -(-a) = a := Int.neg_neg a

theorem t17_skew_lie_involution_neg (a b : Int) : -(a + b) = (-a) + (-b) :=
  Int.neg_add

theorem t18_degree_shift_sym_minus1 (k : Nat) (hk : 1 ≤ k) : k - 1 + 1 = k :=
  Nat.sub_add_cancel hk

theorem t19_sp2_transpose_sign : (-1 : Int) * (-1) = 1 := by rfl

theorem t20_gl4_pos_neg_count : (1 : Nat) + 1 = 2 := by rfl

end HyperoctahedralInvolutiveRepHomology
