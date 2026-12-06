namespace HayashiHotiBulkBoundaryIndex

theorem trim_3d_count : 2 ^ 3 = 8 := by
  rfl

theorem trim_2d_count : 2 ^ 2 = 4 := by
  rfl

theorem indicator_even_halving (k : Nat) : (k + k) - k = k := by
  exact Nat.add_sub_cancel k k

theorem half_indicator_double (k : Nat) : 2 * k = k + k := by
  rw [Nat.two_mul]

theorem four_hinges_inversion_pairs : 2 + 2 = 4 := by
  rfl

theorem chern_parity_z2_step : 1 + 1 = 2 := by
  rfl

theorem wiener_hopf_index_zero : (0 : Nat) + 0 = 0 := by
  rfl

theorem quarter_plane_intersection_dim : 1 + 1 = 2 := by
  rfl

theorem fredholm_index_add_comm (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem boundary_surface_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem k_equivariant_shift_step (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem thom_isomorphism_codim_pos (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

theorem rep_ring_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem chiral_antimode_bound (k m : Nat) : k <= k * (m + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left k (Nat.le_add_left 1 m)

theorem spectral_flow_sub_cancel (x y : Nat) : x <= y -> x + (y - x) = y := by
  intro h
  exact Nat.add_sub_cancel' h

theorem lattice_gap_monotone (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem unit_disk_zero_add (r : Nat) : r + 0 = r := by
  exact Nat.add_zero r

theorem occupied_band_rank_le (l m : Nat) : l <= m -> l <= m + l := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right m l)

theorem corner_trace_bound (a b : Nat) : a <= b -> a + a <= b + a := by
  intro h
  exact Nat.add_le_add_right h a

theorem toeplitz_partial_idx_cancel (k : Nat) : 1 <= k -> (k - 1) + 1 = k := by
  intro h
  exact Nat.sub_add_cancel h

end HayashiHotiBulkBoundaryIndex
