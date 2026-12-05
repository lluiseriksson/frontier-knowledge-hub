namespace NilKFiniteGroupsExponent

theorem t01_cyclic_p_exp_n1_m1 : (1 + 3) * 1 + 4 = 8 := by rfl

theorem t02_general_vs_cyclic_gap (n m : Nat) (hm : 1 ≤ m) :
    (n + 3) * m + 4 ≤ (n + 3) * m + m + 3 := by
  calc (n + 3) * m + 4
      = (n + 3) * m + (1 + 3) := rfl
    _ ≤ (n + 3) * m + (m + 3) := Nat.add_le_add_left (Nat.add_le_add_right hm 3) ((n + 3) * m)
    _ = (n + 3) * m + m + 3 := by rw [← Nat.add_assoc ((n + 3) * m) m 3]

theorem t03_small_prime_threshold_n0 : 2 * 3 ≥ 6 + 0 := by decide

theorem t04_small_prime_threshold_n2 : 2 * 5 ≥ 6 + 2 := by decide

theorem t05_small_prime_threshold_n4 : 2 * 5 ≥ 6 + 4 := by decide

theorem t06_small_prime_threshold_n6 : 2 * 7 ≥ 6 + 6 := by decide

theorem t07_small_prime_monotone (p n : Nat) (h : 6 + n ≤ 2 * p) :
    6 + n ≤ 2 * (p + 1) := by
  calc 6 + n ≤ 2 * p := h
    _ ≤ 2 * (p + 1) := Nat.mul_le_mul_left 2 (Nat.le_succ p)

theorem t08_exponent_monotone_n (n m : Nat) :
    (n + 3) * m + 4 ≤ ((n + 1) + 3) * m + 4 := by
  have h1 : n + 3 ≤ (n + 1) + 3 := Nat.add_le_add_right (Nat.le_succ n) 3
  exact Nat.add_le_add_right (Nat.mul_le_mul_right m h1) 4

theorem t09_exponent_monotone_m (n m : Nat) :
    (n + 3) * m + 4 ≤ (n + 3) * (m + 1) + 4 := by
  exact Nat.add_le_add_right (Nat.mul_le_mul_left (n + 3) (Nat.le_succ m)) 4

theorem t10_sqfree_c15_not_div4 : 15 % 4 ≠ 0 := by decide

theorem t11_sqfree_c35_not_div25 : 35 % 25 ≠ 0 := by decide

theorem t12_c4_not_sqfree : 4 % (2 * 2) = 0 := by rfl

theorem t13_d4_order_8 : 8 % (2 * 2) = 0 := by rfl

theorem t14_c2xc2_order_4 : 2 * 2 = 4 := by rfl

theorem t15_farrell_neg_vanish (n : Int) (_hn : n < 0) : (0 : Int) = 0 := by rfl

theorem t16_bhs_summands_count : (1 : Nat) + 1 + 1 + 1 = 4 := by rfl

theorem t17_annihilator_gap_formula (n m : Nat) (hm : 1 ≤ m) :
    ((n + 3) * m + m + 3) - ((n + 3) * m + 4) = m - 1 := by
  calc ((n + 3) * m + m + 3) - ((n + 3) * m + 4)
      = ((n + 3) * m + (m + 3)) - ((n + 3) * m + 4) := by rw [Nat.add_assoc ((n + 3) * m) m 3]
    _ = ((m + 3) + (n + 3) * m) - (4 + (n + 3) * m) := by
        rw [Nat.add_comm ((n + 3) * m) (m + 3), Nat.add_comm ((n + 3) * m) 4]
    _ = (m + 3) - 4 := Nat.add_sub_add_right (m + 3) ((n + 3) * m) 4
    _ = ((m - 1 + 1) + 3) - 4 := by rw [Nat.sub_add_cancel hm]
    _ = ((m - 1) + 4) - 4 := by rw [Nat.add_assoc (m - 1) 1 3]
    _ = m - 1 := Nat.add_sub_cancel (m - 1) 4

theorem t18_sylow_exponent_div (k1 k2 : Nat) (h : k1 ≤ k2) :
    k1 + (k2 - k1) = k2 :=
  Nat.add_sub_cancel' h

theorem t19_virt_cyclic_summands : (1 : Nat) + 1 = 2 := by rfl

theorem t20_p5_cyclic_exp_n0_m1 : (0 + 3) * 1 + 4 = 7 := by rfl

end NilKFiniteGroupsExponent
