namespace QuillenSharblySteinbergHopf

theorem t01_st0_trivial_rank : (2 : Nat) ^ 0 = 1 := by rfl

theorem t02_coprod_terms_n1 : (2 : Nat) ^ 1 = 2 := by rfl

theorem t03_coprod_terms_n2 : (2 : Nat) ^ 2 = 4 := by rfl

theorem t04_coprod_terms_n3 : (2 : Nat) ^ 3 = 8 := by rfl

theorem t05_three_shuffle_n3 : (3 : Nat) ^ 3 = 27 := by rfl

theorem t06_proper_subspaces_n (n : Nat) (hn : 1 ≤ n) : 2 ≤ 2 ^ n := by
  calc 2 = 2 ^ 1 := rfl
    _ ≤ 2 ^ n := Nat.pow_le_pow_right (by decide : 0 < 2) hn

theorem t07_join_rank_add (m n : Nat) : m + n = n + m :=
  Nat.add_comm m n

theorem t08_join_rank_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem t09_antipode_primitive (x : Int) : (-x) + x = 0 := by
  rw [Int.add_comm (-x) x, ← Int.sub_eq_add_neg, Int.sub_self]

theorem t10_koszul_sign_sq_even : (1 : Int) * 1 = 1 := by rfl

theorem t11_koszul_sign_sq_odd : (-1 : Int) * (-1) = 1 := by rfl

theorem t12_left_counit_sign : (1 : Int) * 1 = 1 := by rfl

theorem t13_right_counit_sign : (1 : Int) * 1 = 1 := by rfl

theorem t14_coassoc_3shuffle_n2 : (3 : Nat) ^ 2 = 9 := by rfl

theorem t15_coassoc_3shuffle_n4 : (3 : Nat) ^ 4 = 81 := by rfl

theorem t16_sharbly_shift_deg (n k : Nat) : (n + k) - n = k :=
  Nat.add_sub_cancel_left n k

theorem t17_quillen_shift_deg (n k : Nat) : (k + n) - n = k :=
  Nat.add_sub_cancel k n

theorem t18_bidegree_sum_comm (m1 m2 k1 k2 : Nat) :
    (m1 + m2) + (k1 + k2) = (m1 + k1) + (m2 + k2) := by
  calc (m1 + m2) + (k1 + k2)
      = ((m1 + m2) + k1) + k2 := by rw [← Nat.add_assoc (m1 + m2) k1 k2]
    _ = (m1 + (m2 + k1)) + k2 := by rw [Nat.add_assoc m1 m2 k1]
    _ = (m1 + (k1 + m2)) + k2 := by rw [Nat.add_comm m2 k1]
    _ = ((m1 + k1) + m2) + k2 := by rw [← Nat.add_assoc m1 k1 m2]
    _ = (m1 + k1) + (m2 + k2) := Nat.add_assoc (m1 + k1) m2 k2

theorem t19_odd_wheel_bidegree : 2 * 3 - 3 = 3 := by rfl

theorem t20_hopf_unit_empty_zero : (0 : Nat) + 0 = 0 := by rfl

end QuillenSharblySteinbergHopf
