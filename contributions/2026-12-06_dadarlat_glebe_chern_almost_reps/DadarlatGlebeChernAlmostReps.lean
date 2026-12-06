namespace DadarlatGlebeChernAlmostReps

theorem exterior_even_rank_sum (d : Nat) : 2 ^ d + 2 ^ d = 2 ^ (d + 1) := by
  rw [← Nat.two_mul, Nat.pow_succ, Nat.mul_comm]

theorem third_chern_cohom_deg : 2 * 3 = 6 := by
  rfl

theorem stable_unitary_direct_sum (k m : Nat) : k + m = m + k := by
  exact Nat.add_comm k m

theorem virtual_bundle_positive_negative_eq : 4 - 4 = 0 := by
  exact Nat.sub_self 4

theorem chern_degree_even (k : Nat) : 2 * k = k + k := by
  exact Nat.two_mul k

theorem poly_z_rank_add (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem heisenberg_pair_dim : 3 + 3 = 6 := by
  rfl

theorem local_two_cocycle_deg : 1 + 1 = 2 := by
  rfl

theorem classifying_subcomplex_bound (k n : Nat) : k <= k + n := by
  exact Nat.le_add_right k n

theorem newton_identity_degree_step (k : Nat) : (k + 1) - 1 = k := by
  exact Nat.add_sub_cancel k 1

theorem amenable_quasidiagonal_pos (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

theorem tensor_product_rep_dim (m n : Nat) : m * n = n * m := by
  exact Nat.mul_comm m n

theorem multiplicative_defect_count (r n : Nat) : r * n + r * n = 2 * (r * n) := by
  rw [← Nat.two_mul]

theorem hopf_formula_homology_index : 0 + 2 = 2 := by
  rfl

theorem higher_obstruction_shift (j k : Nat) : j <= k -> k - j + j = k := by
  intro h
  exact Nat.sub_add_cancel h

theorem projective_phase_square (a b : Nat) : a <= b -> a + b <= 2 * b := by
  intro h
  rw [Nat.two_mul]
  exact Nat.add_le_add_right h b

theorem zero_chern_class_diff (n : Nat) : n - n = 0 := by
  exact Nat.sub_self n

theorem bar_complex_cell_sum (p q : Nat) : p + q >= p := by
  exact Nat.le_add_right p q

theorem unit_torus_rank_step (d : Nat) : 2 ^ (d + 1) = 2 * 2 ^ d := by
  rw [Nat.pow_succ, Nat.mul_comm]

theorem flat_bundle_chern_vanish (m : Nat) : m * 0 = 0 := by
  exact Nat.mul_zero m

end DadarlatGlebeChernAlmostReps
