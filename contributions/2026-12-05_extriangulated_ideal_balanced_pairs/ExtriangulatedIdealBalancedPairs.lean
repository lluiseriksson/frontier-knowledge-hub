namespace ExtriangulatedIdealBalancedPairs

theorem t01_exangle_obj_minus_morph (n : Nat) : (n + 2) - (n + 1) = 1 := by
  calc (n + 2) - (n + 1)
      = ((n + 1) + 1) - (n + 1) := rfl
    _ = (1 + (n + 1)) - (n + 1) := by rw [Nat.add_comm (n + 1) 1]
    _ = 1 := Nat.add_sub_cancel 1 (n + 1)

theorem t02_exangle_morph_count (n : Nat) : n + 1 = 1 + n :=
  Nat.add_comm n 1

theorem t03_ideal_pullback_comm (c i d : Int) : d * (c * i) = c * (i * d) := by
  calc d * (c * i)
      = (c * i) * d := Int.mul_comm d (c * i)
    _ = c * (i * d) := Int.mul_assoc c i d

theorem t04_ideal_pushout_comm (a i d : Int) : a * (i * d) = i * (a * d) := by
  calc a * (i * d)
      = (a * i) * d := (Int.mul_assoc a i d).symm
    _ = (i * a) * d := by rw [Int.mul_comm a i]
    _ = i * (a * d) := Int.mul_assoc i a d

theorem t05_exact_length_n1 : (1 : Nat) + 2 = 3 := by rfl

theorem t06_exact_length_n2 : (2 : Nat) + 2 = 4 := by rfl

theorem t07_galois_antisym (k1 k2 : Nat) (h1 : k1 ≤ k2) (h2 : k2 ≤ k1) : k1 = k2 :=
  Nat.le_antisymm h1 h2

theorem t08_even_exangle_alt_zero : (2 : Int) + (-2) = 0 := by rfl

theorem t09_odd_exangle_alt_step (a : Int) : a + (-a) = 0 := by
  rw [← Int.sub_eq_add_neg, Int.sub_self]

theorem t10_ideal_pair_uniqueness (i1 i2 j : Nat) (h1 : i1 = j) (h2 : i2 = j) : i1 = i2 :=
  Eq.trans h1 h2.symm

theorem t11_galois_closure_idem (n : Nat) : n + 0 = n := Nat.add_zero n

theorem t12_dual_closure_flip (a b : Int) : (-a) * b = -(a * b) :=
  Int.neg_mul a b

theorem t13_extension_closure_mid (k n : Nat) (h : k ≤ n) : k + (n - k) = n :=
  Nat.add_sub_cancel' h

theorem t14_cotorsion_triple_rank : (1 : Nat) + 1 + 1 = 3 := by rfl

theorem t15_resolution_step_diff (m : Nat) (hm : 1 ≤ m) : m - 1 + 1 = m :=
  Nat.sub_add_cancel hm

theorem t16_pullback_ext_zero (c : Int) : c * 0 = 0 := Int.mul_zero c

theorem t17_pushout_ext_zero (a : Int) : a * 0 = 0 := Int.mul_zero a

theorem t18_precover_factor_id (f : Int) : f * 1 = f := Int.mul_one f

theorem t19_subfunctor_split_sum : (0 : Int) + 0 = 0 := by rfl

theorem t20_extriangulated_n_ge_1 (n : Nat) (hn : 1 ≤ n) : 3 ≤ n + 2 :=
  Nat.add_le_add_right hn 2

end ExtriangulatedIdealBalancedPairs
