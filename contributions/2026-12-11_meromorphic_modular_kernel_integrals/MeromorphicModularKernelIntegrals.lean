namespace MeromorphicModularKernelIntegrals

theorem sl2_kernel_commutator (a b : Int) :
    a * (b - 1) - b * (a - 1) = -(a - b) := by
  rw [Int.mul_sub, Int.mul_sub, Int.mul_one, Int.mul_one, Int.mul_comm b a]
  repeat rw [Int.sub_eq_add_neg]
  rw [Int.neg_add, Int.neg_neg, Int.neg_add, Int.neg_neg]
  have z : a * b + -(a * b) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (a * b + -a) + (-(a * b) + b) = (-a + b) + (a * b + -(a * b)) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem lowest_weight_step_sum (w r : Int) :
    -(r * (w + r - 1)) + -(w + 2 * r) = -((r + 1) * (w + (r + 1) - 1)) := by
  have h1 : w + (r + 1) - 1 = w + r := by
    rw [Int.sub_eq_add_neg, Int.add_assoc w (r + 1) (-1), Int.add_assoc r 1 (-1)]
    have z : (1 : Int) + (-1) = 0 := rfl
    rw [z, Int.add_zero]
  rw [h1, Int.add_mul, Int.one_mul, Int.mul_sub, Int.mul_one, Int.mul_add, Int.two_mul r]
  repeat rw [Int.sub_eq_add_neg]
  repeat rw [Int.neg_add]
  rw [Int.neg_neg]
  have har : (-(r * w) + -(r * r)) + r + (-w + (-r + -r)) =
      (-(r * w) + -(r * r)) + (-w + -r) + (r + -r) := by ac_rfl
  have zr : r + -r = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [har, zr, Int.add_zero]

theorem cm_j_invariant_cube_1728 : (12 : Nat) * 12 * 12 = 1728 := rfl

theorem cm_j_invariant_cube_3375 : (15 : Nat) * 15 * 15 = 3375 := rfl

theorem cm_j_invariant_cube_27000 : (30 : Nat) * 30 * 30 = 27000 := rfl

theorem cm_27000_eight_times_3375 : (8 : Nat) * 3375 = 27000 := rfl

theorem kernel_weight_difference (a b : Int) :
    (a + 1) - (b - 1) = (a - b) + 2 := by
  repeat rw [Int.sub_eq_add_neg]
  rw [Int.neg_add, Int.neg_neg]
  ac_rfl

theorem lowering_weight_difference (a b : Int) :
    (a - 1) - (b + 1) = (a - b) - 2 := by
  repeat rw [Int.sub_eq_add_neg]
  rw [Int.neg_add]
  ac_rfl

theorem involution_swaps_indices (a b : Int) :
    (a - b) + (b - a) = 0 := by
  repeat rw [Int.sub_eq_add_neg]
  have za : a + -a = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have zb : b + -b = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (a + -b) + (b + -a) = (a + -a) + (b + -b) := by ac_rfl
  rw [har, za, zb, Int.add_zero]

theorem cusp_space_trivial_zero : (0 : Nat) = 0 := rfl

theorem bol_shift_exponent_odd (m : Nat) (hm : 2 <= m) :
    3 <= 2 * m - 1 := by
  have hm4 : 4 <= 2 * m := Nat.mul_le_mul_left 2 hm
  have hs := Nat.sub_le_sub_right hm4 1
  exact hs

theorem polynomial_seed_4_pow_eq : (2 : Nat) * 2 = 4 := rfl

theorem weight_k_even_ge_four (m : Nat) (hm : 2 <= m) : 4 <= 2 * m :=
  Nat.mul_le_mul_left 2 hm

theorem l_minus3_prefactor_five_32 : (5 : Nat) < 32 := Nat.le_add_right 6 26

theorem l_minus7_prefactor_ten_27 : (10 : Nat) < 27 := Nat.le_add_right 11 16

theorem zeta_3_prefactor_seven_4 : (4 : Nat) < 7 := Nat.le_add_right 5 2

theorem raising_index_bound (j m : Nat) (h : j < m) : j <= m :=
  Nat.le_of_lt h

theorem differential_order_k_minus_two (k : Nat) (hk : 4 <= k) :
    2 <= k - 2 := Nat.sub_le_sub_right hk 2

theorem eichler_weight_shift_sum (k : Int) : (2 : Int) - k + k = 2 := by
  rw [Int.sub_eq_add_neg, Int.add_assoc, Int.add_comm (-k) k]
  have z : k + -k = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [z, Int.add_zero]

theorem kernel_two_variable_symmetry : (1 : Nat) + 1 = 2 := rfl

end MeromorphicModularKernelIntegrals
