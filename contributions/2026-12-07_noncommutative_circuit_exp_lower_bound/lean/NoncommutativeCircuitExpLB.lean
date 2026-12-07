namespace NoncommutativeCircuitExpLB

def intervalCount (n : Nat) : Nat := n * (n + 1) / 2 + 1

def sumGateExpansion (n : Nat) : Nat := intervalCount n

def prodGateMultCount (n : Nat) : Nat := n * (n + 1) * (n + 5) / 6 + 1

def prodGateTotalGates (n : Nat) : Nat := prodGateMultCount n + n * (n + 1) / 2

def isBalancedLen (n len : Nat) : Bool :=
  Nat.ble n (3 * len) && Nat.blt (3 * len) (2 * n)

def maxChildLen (a b : Nat) : Nat := Nat.max a b

theorem interval_count_zero : intervalCount 0 = 1 := rfl

theorem interval_count_three : intervalCount 3 = 7 := rfl

theorem interval_count_positive (n : Nat) : 1 <= intervalCount n := by
  unfold intervalCount
  exact Nat.le_add_left 1 (n * (n + 1) / 2)

theorem sum_gate_expansion_eq_intervals (n : Nat) :
    sumGateExpansion n = intervalCount n := rfl

theorem prod_mult_one : prodGateMultCount 1 = 3 := rfl

theorem prod_mult_three : prodGateMultCount 3 = 17 := rfl

theorem prod_mult_pos (n : Nat) : 1 <= prodGateMultCount n := by
  unfold prodGateMultCount
  exact Nat.le_add_left 1 (n * (n + 1) * (n + 5) / 6)

theorem max_child_ge_left (a b : Nat) : a <= maxChildLen a b :=
  Nat.le_max_left a b

theorem max_child_ge_right (a b : Nat) : b <= maxChildLen a b :=
  Nat.le_max_right a b

theorem double_max_child_ge_sum (a b : Nat) : a + b <= 2 * maxChildLen a b := by
  rw [Nat.two_mul]
  exact Nat.add_le_add (max_child_ge_left a b) (max_child_ge_right a b)

theorem balanced_child_descent (n a b : Nat) (hParent : 2 * n <= 3 * (a + b)) :
    n <= 3 * maxChildLen a b := by
  have h1 : 3 * (a + b) <= 3 * (2 * maxChildLen a b) :=
    Nat.mul_le_mul_left 3 (double_max_child_ge_sum a b)
  have h2 : 2 * n <= 2 * (3 * maxChildLen a b) := by
    have hswap : 3 * (2 * maxChildLen a b) = 2 * (3 * maxChildLen a b) := by
      rw [← Nat.mul_assoc 3 2 _, Nat.mul_comm 3 2, Nat.mul_assoc 2 3 _]
    rw [← hswap]
    exact Nat.le_trans hParent h1
  exact Nat.le_of_mul_le_mul_left h2 (Nat.succ_pos 1)

theorem balanced_exists_n3 : isBalancedLen 3 1 = true := rfl

theorem balanced_exists_n4_len2 : isBalancedLen 4 2 = true := rfl

theorem balanced_exists_n5_len2 : isBalancedLen 5 2 = true := rfl

theorem balanced_exists_n6_len2 : isBalancedLen 6 2 = true := rfl

theorem ordered_word_len_split (i k j : Nat) (hik : i <= k + 1) (hkj : k <= j) :
    (k + 1 - i) + (j - k) = j + 1 - i := by
  rw [← Nat.sub_add_comm hik]
  rw [Nat.add_comm k 1, Nat.add_assoc 1 k (j - k), Nat.add_comm k (j - k)]
  rw [Nat.sub_add_cancel hkj, Nat.add_comm 1 j]

theorem ordered_basis_cardinality_3 : 2 ^ 3 = 8 := rfl

theorem ordered_split_basis_factor (a b : Nat) :
    2 ^ a * 2 ^ b = 2 ^ (a + b) :=
  (Nat.pow_add 2 a b).symm

theorem intervals_monotone (n m : Nat) (h : n <= m) :
    intervalCount n <= intervalCount m := by
  unfold intervalCount
  have hm : n * (n + 1) <= m * (m + 1) :=
    Nat.mul_le_mul h (Nat.add_le_add_right h 1)
  exact Nat.add_le_add_right (Nat.div_le_div_right hm) 1

theorem prod_total_ge_mult (n : Nat) :
    prodGateMultCount n <= prodGateTotalGates n :=
  Nat.le_add_right (prodGateMultCount n) (n * (n + 1) / 2)

end NoncommutativeCircuitExpLB
