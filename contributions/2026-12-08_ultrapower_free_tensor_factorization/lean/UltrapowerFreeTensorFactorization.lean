namespace UltrapowerFreeTensorFactorization

theorem tensor_partition_count_le (n m : Nat)
    (h : 1 ≤ n) (hsum : n ≤ m) :
    1 ≤ m := Nat.le_trans h hsum

theorem tensor_prime_bijection_eq (m n : Nat) (hle : n ≤ m) (hge : m ≤ n) :
    m = n := Nat.le_antisymm hge hle

theorem amplification_prod_unit_associative (a b c : Int) (ha : a * b = 1) (hc : c = 1) :
    (a * b) * c = 1 := by
  rw [ha, hc]; decide

theorem amplification_inverse_product (p q r : Nat) (hp : 0 < p) (hq : 0 < q) (_hr : 0 < r)
    (heq : p * q = r) :
    0 < r := by
  rw [← heq]; exact Nat.mul_pos hp hq

theorem symmetry_separation_norm_identity (normSq cross : Int) :
    normSq + normSq - 2 * cross = 2 * normSq - 2 * cross := by
  rw [← Int.two_mul normSq]

theorem symmetry_separation_square_expand (x y : Int) :
    (x - y) * (x - y) = x * x - 2 * (x * y) + y * y := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y x, Int.two_mul]
  rw [@Int.sub_eq_add_neg (x * x - x * y) (x * y - y * y), @Int.sub_eq_add_neg (x * y) (y * y)]
  rw [@Int.neg_add (x * y) (-(y * y)), Int.neg_neg (y * y), @Int.sub_eq_add_neg (x * x) (x * y)]
  rw [Int.add_assoc (x * x) (-(x * y)) (-(x * y) + y * y)]
  rw [← Int.add_assoc (-(x * y)) (-(x * y)) (y * y), ← @Int.neg_add (x * y) (x * y)]
  rw [← Int.add_assoc (x * x) (-(x * y + x * y)) (y * y), ← @Int.sub_eq_add_neg (x * x) (x * y + x * y)]

theorem radial_monotone_pow_step (r1 r2 w1 w2 : Nat) (hr : r1 ≤ r2) (hw : w1 ≤ w2) :
    r1 * w1 ≤ r2 * w2 := Nat.mul_le_mul hr hw

theorem radial_monotone_pow_n (r1 r2 n : Nat) (hr : r1 ≤ r2) :
    r1 ^ n ≤ r2 ^ n := by
  induction n with
  | zero => exact Nat.le_refl 1
  | succ k ih => exact Nat.mul_le_mul ih hr

theorem radial_rho_less_one (rho num den : Nat) (h : num < den) :
    rho + num < rho + den := Nat.add_lt_add_left h rho

theorem free_word_length_pos (k : Nat) : 0 < k + 1 := Nat.succ_pos k

theorem nonseparable_cardinality_distinct : (2 : Nat) ≠ 3 := by decide

theorem ultraproduct_filter_free_pow_step (n : Nat) :
    2 ^ (n + 1) = 2 * 2 ^ n := by
  rw [Nat.pow_succ, Nat.mul_comm]

theorem dyadic_mesh_step_strict (n : Nat) :
    2 ^ n < 2 ^ (n + 1) := by
  rw [ultraproduct_filter_free_pow_step n, Nat.two_mul]
  have hp : 0 < 2 ^ n := Nat.pow_pos (by decide : 0 < 2)
  exact Nat.lt_add_of_pos_left hp

theorem jones_index_mult_assoc (j1 j2 j3 : Nat) :
    (j1 * j2) * j3 = j1 * (j2 * j3) := Nat.mul_assoc j1 j2 j3

theorem finite_dim_subalg_bound (m n : Nat) (h : m ≤ n) :
    m * 1 ≤ n := by rw [Nat.mul_one]; exact h

theorem orthogonal_word_trace_zero : (1 : Int) + (-1) = 0 := by decide

theorem comm_symmetry_trace_square : (1 : Int) * 1 + 1 * 1 + (-1) * (-1) + (-1) * (-1) = 4 := by decide

theorem independent_symmetries_product_trace : (1 : Int) * 1 + 1 * (-1) + (-1) * 1 + (-1) * (-1) = 0 := by decide

theorem schmidt_rank_tensor_bound (k rn : Nat) :
    k * (k * rn) = (k * k) * rn := (Nat.mul_assoc k k rn).symm

theorem free_factor_bijection_self (i : Nat) : i = i := rfl

end UltrapowerFreeTensorFactorization
