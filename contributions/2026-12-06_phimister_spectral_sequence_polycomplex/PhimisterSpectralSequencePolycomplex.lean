namespace PhimisterSpectralSequencePolycomplex

theorem bicomplex_filtration_count : 2 * 2 - 2 = 2 := by
  rfl

theorem tricomplex_filtration_count : 2 * 2 * 2 - 2 = 6 := by
  rfl

theorem bicomplex_deg2_summands : 1 + 2 = 3 := by
  rfl

theorem tricomplex_deg2_summands : 3 + 3 = 6 := by
  rfl

theorem canonically_bounded_top (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem polydegree_sum_comm (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem filtration_nesting_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem subcomplex_slice_cancel (p q : Nat) : p <= q -> p + (q - p) = q := by
  intro h
  exact Nat.add_sub_cancel' h

theorem filtration_step_double (k : Nat) : k + k = 2 * k := by
  rw [<- Nat.two_mul]

theorem total_degree_pos (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

theorem page_r_differential_monotone (p r : Nat) : p <= p + r := by
  exact Nat.le_add_right p r

theorem coboundary_zero_sub (n r : Nat) : n - r <= n := by
  exact Nat.sub_le n r

theorem edge_morphism_step (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem inclusion_subset_monotone (a b : Nat) : a <= b -> a <= b + a := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right b a)

theorem tensor_dim_comm (m n : Nat) : m * n = n * m := by
  exact Nat.mul_comm m n

theorem block_matrix_width_le (m r : Nat) : m <= m * (r + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left m (Nat.le_add_left 1 r)

theorem filtration_bottom_zero (k : Nat) : k + 0 = k := by
  exact Nat.add_zero k

theorem grading_nonneg (x : Nat) : 0 <= x := by
  exact Nat.zero_le x

theorem differential_shift_two (k : Nat) : (k + 2) - 2 = k := by
  exact Nat.add_sub_cancel k 2

theorem zero_page_base : (0 : Nat) + 0 = 0 := by
  rfl

end PhimisterSpectralSequencePolycomplex
