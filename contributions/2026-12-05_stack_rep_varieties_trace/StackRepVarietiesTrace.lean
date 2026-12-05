namespace StackRepVarietiesTrace

theorem t01_shifted_symplectic_sum (d : Int) : (2 - d) + d = 2 := by
  rw [Int.sub_eq_add_neg, Int.add_assoc 2 (-d) d, Int.add_left_neg d, Int.add_zero]

theorem t02_cy2_goldman_zero_shift : (2 : Int) - 2 = 0 := by rfl

theorem t03_cy3_minus_one_shift : (2 : Int) - 3 = -1 := by rfl

theorem t04_gln_torsor_dim (n : Nat) : n * n + 0 = n * n :=
  Nat.add_zero (n * n)

theorem t05_torsor_fiber_cancel (m n : Nat) (hm : 1 ≤ m) :
    m * (n * n) - (m - 1) * (n * n) = n * n := by
  have h1 : m = (m - 1) + 1 := (Nat.sub_add_cancel hm).symm
  rw [h1, Nat.add_mul (m - 1) 1 (n * n), Nat.one_mul (n * n),
      Nat.add_comm ((m - 1) * (n * n)) (n * n)]
  exact Nat.add_sub_cancel (n * n) ((m - 1) * (n * n))

theorem t06_free_alg_rep_dim (m n : Nat) :
    (m + 1) * (n * n) = m * (n * n) + n * n := by
  rw [Nat.add_mul m 1 (n * n), Nat.one_mul (n * n)]

theorem t07_commuting_pair_deg (n : Nat) : 2 * (n * n) - n * n = n * n := by
  rw [Nat.two_mul (n * n), Nat.add_sub_cancel]

theorem t08_connes_sb_cycle (m : Nat) (hm : 2 ≤ m) :
    (m - 2) + 1 = m - 1 := by
  have h : m - 2 + 2 = m := Nat.sub_add_cancel hm
  have h1 : (m - 2 + 1) + 1 = m := by
    rw [Nat.add_assoc (m - 2) 1 1]
    exact h
  calc (m - 2) + 1 = ((m - 2 + 1) + 1) - 1 := (Nat.add_sub_cancel (m - 2 + 1) 1).symm
    _ = m - 1 := by rw [h1]

theorem t09_hc_s1_coinvariant_shift : (0 : Nat) + 1 = 1 := by rfl

theorem t10_gl1_line_bundle_dim : (1 : Nat) * 1 = 1 := by rfl

theorem t11_gl2_dim : (2 : Nat) * 2 = 4 := by rfl

theorem t12_gl3_dim : (3 : Nat) * 3 = 9 := by rfl

theorem t13_quot_framing_rank (n : Nat) : n + 0 = n := Nat.add_zero n

theorem t14_affine_fourfold_chain : (4 : Nat) = 1 + 3 := by rfl

theorem t15_hh_to_l_triv_action : (0 : Nat) * 1 = 0 := by rfl

theorem t16_pullback_fiber_square (a b : Nat) : a + b - b = a :=
  Nat.add_sub_cancel a b

theorem t17_cy1_plus_one_shift : (2 : Int) - 1 = 1 := by rfl

theorem t18_cy0_two_shift : (2 : Int) - 0 = 2 := by rfl

theorem t19_char_stack_dim_zero_when_m1 (n : Nat) :
    1 * (n * n) - n * n = 0 := by
  rw [Nat.one_mul (n * n), Nat.sub_self]

theorem t20_univ_sheaf_torsion_length (n : Nat) (hn : 0 < n) : 1 ≤ n := hn

end StackRepVarietiesTrace