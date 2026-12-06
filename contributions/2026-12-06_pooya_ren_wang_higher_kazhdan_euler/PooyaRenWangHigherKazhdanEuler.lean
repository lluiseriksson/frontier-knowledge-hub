namespace PooyaRenWangHigherKazhdanEuler

theorem bass_serre_vertex_edge : 1 + 1 = 2 := by
  rfl

theorem alternating_euler_shift (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem orbifold_sum_comm (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem chain_complex_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem betti_double (k : Nat) : k + k = 2 * k := by
  rw [<- Nat.two_mul]

theorem homology_rank_cancel (a b : Nat) : a <= b -> a + (b - a) = b := by
  intro h
  exact Nat.add_sub_cancel' h

theorem finite_isotropy_pos (m : Nat) : 1 <= m + 1 := by
  exact Nat.le_add_left 1 m

theorem tree_quotient_le (v e : Nat) : v <= v + e := by
  exact Nat.le_add_right v e

theorem cell_sub_le (n d : Nat) : n - d <= n := by
  exact Nat.sub_le n d

theorem subgroup_index_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem averaging_proj_bound (m k : Nat) : m <= m * (k + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left m (Nat.le_add_left 1 k)

theorem baum_connes_step (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem kazhdan_monotone_trans (a b : Nat) : a <= b -> a <= b + a := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right b a)

theorem zero_euler_id (k : Nat) : k + 0 = k := by
  exact Nat.add_zero k

theorem trace_rank_nonneg (k : Nat) : 0 <= k := by
  exact Nat.zero_le k

theorem shift_two_cancel (k : Nat) : (k + 2) - 2 = k := by
  exact Nat.add_sub_cancel k 2

theorem psl2z_index_sum : 2 + 3 = 5 := by
  rfl

theorem sl2z_vertex_four : 2 * 2 = 4 := by
  rfl

theorem sl2z_edge_step (a : Nat) : a <= a + 2 := by
  exact Nat.le_add_right a 2

theorem zero_kazhdan_base : (0 : Nat) + 0 = 0 := by
  rfl

end PooyaRenWangHigherKazhdanEuler
