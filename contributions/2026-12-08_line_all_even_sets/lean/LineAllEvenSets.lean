namespace LineAllEvenSets

def laeSize (d : Nat) : Nat := 8 * (5 ^ (d - 2))

def completeSize (n : Nat) : Nat := 14 * n + 8

def liftSetSize (m : Nat) : Nat := 4 * m + 1

theorem lae_d2_eq_8 : laeSize 2 = 8 := by rfl

theorem lae_d3_eq_40 : laeSize 3 = 40 := by rfl

theorem lae_d4_eq_200 : laeSize 4 = 200 := by rfl

theorem lae_recurrence (d : Nat) (h : 2 ≤ d) :
    laeSize (d + 1) = 5 * laeSize d := by
  unfold laeSize
  have hd : d + 1 - 2 = (d - 2) + 1 := by
    rw [Nat.sub_add_comm h]
  rw [hd, Nat.pow_succ, ← Nat.mul_assoc 8 (5 ^ (d - 2)) 5, Nat.mul_comm (8 * 5 ^ (d - 2)) 5]

theorem lae_always_even (d : Nat) :
    laeSize d = 2 * (4 * (5 ^ (d - 2))) := by
  unfold laeSize
  rw [← Nat.mul_assoc 2 4 (5 ^ (d - 2))]

theorem lift_set_m1_eq_5 : liftSetSize 1 = 5 := by rfl

theorem lift_set_m2_eq_9 : liftSetSize 2 = 9 := by rfl

theorem lift_set_always_odd (m : Nat) :
    liftSetSize m % 2 = 1 := by
  unfold liftSetSize
  have h4 : 4 * m = 2 * (2 * m) := by rw [← Nat.mul_assoc 2 2 m]
  rw [h4, Nat.mul_add_mod]

theorem complete_size_n1 : completeSize 1 = 22 := by rfl

theorem complete_size_n2 : completeSize 2 = 36 := by rfl

theorem complete_size_always_even (n : Nat) :
    completeSize n = 2 * (7 * n + 4) := by
  unfold completeSize
  rw [Nat.mul_add 2 (7 * n) 4, ← Nat.mul_assoc 2 7 n]

theorem complete_exceeds_n (n : Nat) : n < completeSize n := by
  unfold completeSize
  have h1 : n ≤ 14 * n := Nat.le_mul_of_pos_left n (by decide : 0 < 14)
  exact Nat.lt_of_le_of_lt h1 (Nat.lt_add_of_pos_right (by decide : 0 < 8))

theorem even_prod_of_even (a b : Nat) :
    (2 * a) * b = 2 * (a * b) := Nat.mul_assoc 2 a b

theorem ratio_pair_4_3 : (16 : Nat) * 9 = 12 * 12 := by decide

theorem ratio_neg_inv_cancel (a b : Int) :
    a * (-b) + a * b = 0 := by
  rw [← Int.mul_add a (-b) b, Int.add_left_neg b, Int.mul_zero a]

theorem cross_ratio_denom_nonzero : (-9 - 12 : Int) * 16 ≠ 0 := by decide

theorem seed_s8_point_count : (8 : Nat) % 2 = 0 := by rfl

theorem lifting_set_layers_k3 (p : Nat) :
    (5 : Nat) * (2 * p) = 2 * (5 * p) := by
  rw [← Nat.mul_assoc 5 2 p, Nat.mul_comm 5 2, Nat.mul_assoc 2 5 p]

theorem affine_basis_dim3 : (3 : Nat) + 1 = 4 := by rfl

theorem secant_even_parity_sum (k a : Nat) :
    (k + k) + (a + a) = 2 * (k + a) := by
  rw [← Nat.two_mul k, ← Nat.two_mul a, ← Nat.mul_add 2 k a]

end LineAllEvenSets
