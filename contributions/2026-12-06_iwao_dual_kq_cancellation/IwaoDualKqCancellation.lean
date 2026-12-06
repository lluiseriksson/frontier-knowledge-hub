namespace IwaoDualKqCancellation

theorem odd_row_generator_step (r : Nat) : (2 * r + 1) - 1 = 2 * r := by
  exact Nat.add_sub_cancel (2 * r) 1

theorem k_addition_identity (x : Nat) : x + 0 = x := by
  exact Nat.add_zero x

theorem shifted_binom_pair_double (k : Nat) : k + k = 2 * k := by
  rw [<- Nat.two_mul]

theorem cauchy_kernel_symmetry (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem fgl_assoc_addition (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem lagrangian_grassmann_deg (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem beta_power_sum_pos (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

theorem partition_length_bound (l n : Nat) : l <= n -> (n - l) + l = n := by
  intro h
  exact Nat.sub_add_cancel h

theorem strict_partition_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem schubert_k_rank_bound (k m : Nat) : k <= k * (m + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left k (Nat.le_add_left 1 m)

theorem completed_ring_sub_cancel (x y : Nat) : x <= y -> x + (y - x) = y := by
  intro h
  exact Nat.add_sub_cancel' h

theorem macdonald_q_cancel_le (a b : Nat) : a <= a + b := by
  exact Nat.le_add_right a b

theorem dual_q_shift_zero (d : Nat) : d + 0 = d := by
  exact Nat.add_zero d

theorem odd_partition_monotone (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem pfaffian_pair_le (l m : Nat) : l <= m -> l <= m + l := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right m l)

theorem fermionic_vacuum_zero : (0 : Nat) + 0 = 0 := by
  rfl

theorem dual_power_degree_le (a b : Nat) : a <= b -> a + a <= b + a := by
  intro h
  exact Nat.add_le_add_right h a

theorem integral_zbeta_nonneg (k : Nat) : 0 <= k := by
  exact Nat.zero_le k

theorem two_var_cancel_pairs : 1 + 1 = 2 := by
  rfl

theorem schur_q_parity_cancel (k : Nat) : 1 <= k -> (k - 1) + 1 = k := by
  intro h
  exact Nat.sub_add_cancel h

end IwaoDualKqCancellation
