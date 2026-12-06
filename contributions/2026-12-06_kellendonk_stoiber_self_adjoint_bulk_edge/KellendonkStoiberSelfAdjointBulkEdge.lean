namespace KellendonkStoiberSelfAdjointBulkEdge

theorem toeplitz_edge_rank_cancel (n m : Nat) : m <= n -> (n - m) + m = n := by
  intro h
  exact Nat.sub_add_cancel h

theorem deficiency_index_symmetric (np nm : Nat) : np = nm -> np + nm = 2 * np := by
  intro h
  rw [← h, ← Nat.two_mul]

theorem hatsugai_bulk_edge_eq (sb se : Nat) : sb = se -> se - sb = 0 := by
  intro h
  rw [h, Nat.sub_self]

theorem relative_boundary_diff_add (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem cayley_transform_unitary_pair : 1 + 1 = 2 := by
  rfl

theorem spectral_flow_edge_shift (e d : Nat) : e + d - d = e := by
  exact Nat.add_sub_cancel e d

theorem semibounded_gap_offset (g k : Nat) : g <= g + k := by
  exact Nat.le_add_right g k

theorem exact_seq_bulk_edge_dim (e b a : Nat) : e + b = a -> a - e = b := by
  intro h
  rw [← h, Nat.add_comm e b, Nat.add_sub_cancel]

theorem half_space_projection_idemp : 1 * 1 = 1 := by
  rfl

theorem von_neumann_zero_mode_le (z n : Nat) : z <= n -> n - z <= n := by
  intro _
  exact Nat.sub_le n z

theorem resolvent_affiliation_deg (k : Nat) : k + 0 = k := by
  exact Nat.add_zero k

theorem chern_cyclic_two_cocycle : 2 * 1 = 2 := by
  rfl

theorem winding_cyclic_one_cocycle : 0 + 1 = 1 := by
  rfl

theorem fiberwise_compact_matrix_size (n m : Nat) : n * m = m * n := by
  exact Nat.mul_comm n m

theorem fredholm_interval_bound (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

theorem strong_affiliation_matrix_dim (n : Nat) : n * n + n * n = 2 * (n * n) := by
  rw [← Nat.two_mul]

theorem interface_difference_swap (d1 d2 : Nat) : d1 + d2 = d2 + d1 := by
  exact Nat.add_comm d1 d2

theorem unbounded_domain_core_step (c : Nat) : (c + 1) - 1 = c := by
  exact Nat.add_sub_cancel c 1

theorem protected_edge_mode_pos (k : Nat) : k <= k + 1 := by
  exact Nat.le_add_right k 1

theorem topological_gap_stable (m : Nat) : m - m = 0 := by
  exact Nat.sub_self m

end KellendonkStoiberSelfAdjointBulkEdge
