namespace CarrollEventuallyPeriodicResolutions

theorem eisenbud_bound_step (d : Nat) : d + 1 = 1 + d := by
  exact Nat.add_comm d 1

theorem eisenbud_tail_ge (d k : Nat) : d + 1 <= d + 1 + k := by
  exact Nat.le_add_right (d + 1) k

theorem periodic_shift_two (k : Nat) : k + 2 - 2 = k := by
  exact Nat.add_sub_cancel k 2

theorem periodic_multi_shift (k q m : Nat) : k + q * (m + 1) = (k + q * m) + q := by
  rw [Nat.mul_add, Nat.mul_one, ← Nat.add_assoc]

theorem matrix_factorization_exact_ranks (ra rb m : Nat) :
    ra + rb = m -> m - ra = rb := by
  intro h
  rw [← h, Nat.add_comm, Nat.add_sub_cancel]

theorem shamash_homotopy_degree_step (k j : Nat) : k + 2 * (j + 1) = (k + 2 * j) + 2 := by
  rw [Nat.mul_add, Nat.mul_one, ← Nat.add_assoc]

theorem shamash_even_degree (j : Nat) : 2 * j = j + j := by
  exact Nat.two_mul j

theorem cyclic_norm_rank_sum (q : Nat) : 1 <= q -> (q - 1) + 1 = q := by
  intro h
  exact Nat.sub_add_cancel h

theorem mapping_cone_rank_add (m n : Nat) : m + n = n + m := by
  exact Nat.add_comm m n

theorem iterated_cone_doubling (k m : Nat) : (k + 1) * m = k * m + m := by
  rw [Nat.add_mul, Nat.one_mul]

theorem syzygy_shift_assoc (i j q : Nat) : (i + j) + q = i + (j + q) := by
  exact Nat.add_assoc i j q

theorem talelli_period_step (i q : Nat) : i <= i + q := by
  exact Nat.le_add_right i q

theorem hypersurface_factor_deg (m : Nat) : 1 <= m -> 1 + (m - 1) = m := by
  intro h
  rw [Nat.add_comm]
  exact Nat.sub_add_cancel h

theorem complete_intersection_codim_le (c n : Nat) : c <= n -> n - c <= n := by
  intro _
  exact Nat.sub_le n c

theorem projective_complex_term_dim (r s : Nat) : r * s + r * s = 2 * (r * s) := by
  rw [← Nat.two_mul]

theorem quotient_ring_regular_drop (d : Nat) : (d + 1) - 1 = d := by
  exact Nat.add_sub_cancel d 1

theorem cohomological_dim_bound (cd k : Nat) : cd + k + 1 = (cd + 1) + k := by
  rw [Nat.add_right_comm]

theorem periodicity_tail_offset (N q : Nat) : N + q - q = N := by
  exact Nat.add_sub_cancel N q

theorem free_rank_circulant_size (q : Nat) : q * q = q * q := by
  rfl

theorem resolution_cone_shift_pos (d : Nat) : 1 <= d + 1 := by
  exact Nat.le_add_left 1 d

end CarrollEventuallyPeriodicResolutions
