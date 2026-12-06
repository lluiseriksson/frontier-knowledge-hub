namespace BurgstallerGkKHomologyProduct

theorem level_one_single_split : 1 + 0 = 1 := by
  rfl

theorem m2_matrix_size : 1 + 1 = 2 := by
  rfl

theorem corner_embedding_double (k : Nat) : k + k = 2 * k := by
  rw [<- Nat.two_mul]

theorem splitexact_seq_shift (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem direct_sum_alg_comm (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem composition_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem pullback_deg_cancel (a b : Nat) : a <= b -> a + (b - a) = b := by
  intro h
  exact Nat.add_sub_cancel' h

theorem synthetic_pos (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

theorem ideal_sub_le (m d : Nat) : m - d <= m := by
  exact Nat.sub_le m d

theorem tensor_corner_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem matrix_corner_bound (m k : Nat) : m <= m * (k + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left m (Nat.le_add_left 1 k)

theorem kasparov_cycle_le (a b : Nat) : a <= a + b := by
  exact Nat.le_add_right a b

theorem functor_monotone_step (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem rotation_homotopy_trans (a b : Nat) : a <= b -> a <= b + a := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right b a)

theorem zero_split_identity (k : Nat) : k + 0 = k := by
  exact Nat.add_zero k

theorem grading_degree_nonneg (k : Nat) : 0 <= k := by
  exact Nat.zero_le k

theorem m2_shift_cancel (k : Nat) : (k + 2) - 2 = k := by
  exact Nat.add_sub_cancel k 2

theorem exact_triad_count : 1 + 2 = 3 := by
  rfl

theorem corner_rank_four : 2 * 2 = 4 := by
  rfl

theorem zero_morphism_base : (0 : Nat) + 0 = 0 := by
  rfl

end BurgstallerGkKHomologyProduct
