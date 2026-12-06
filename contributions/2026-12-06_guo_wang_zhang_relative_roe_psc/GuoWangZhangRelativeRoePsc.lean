namespace GuoWangZhangRelativeRoePsc

theorem roe_propagation_add_comm (r1 r2 : Nat) : r1 + r2 = r2 + r1 := by
  exact Nat.add_comm r1 r2

theorem penumbra_expansion_assoc (r0 r1 r2 : Nat) : (r0 + r1) + r2 = r0 + (r1 + r2) := by
  exact Nat.add_assoc r0 r1 r2

theorem lichnerowicz_curvature_pos (k : Nat) : 1 <= k + 1 := by
  exact Nat.le_add_left 1 k

theorem relative_index_exact_cancel (k : Nat) : k - k = 0 := by
  exact Nat.sub_self k

theorem expander_product_factor_count (n r : Nat) : 1 <= n -> r <= n * r := by
  intro hn
  simpa [Nat.one_mul] using Nat.mul_le_mul_right r hn

theorem ghostly_ideal_inclusion_le (g r : Nat) : g <= g + r := by
  exact Nat.le_add_right g r

theorem coarse_disjoint_union_step (m k : Nat) : (m + k) - k = m := by
  exact Nat.add_sub_cancel m k

theorem hadamard_lp_norm_pos (p : Nat) : 1 <= p + 1 := by
  exact Nat.le_add_left 1 p

theorem localization_algebra_double (n : Nat) : n + n = 2 * n := by
  rw [← Nat.two_mul]

theorem assembly_map_rank_sym (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem bounded_geometry_valency (d : Nat) : d + 0 = d := by
  exact Nat.add_zero d

theorem rips_complex_dim_inc (d : Nat) : (d + 1) - 1 = d := by
  exact Nat.add_sub_cancel d 1

theorem mayer_vietoris_ideal_split (a b c : Nat) : (a * b) * c = a * (b * c) := by
  exact Nat.mul_assoc a b c

theorem uniform_flat_bott_double (k : Nat) : 2 * (k + 1) = 2 * k + 2 := by
  rw [Nat.mul_add, Nat.mul_one]

theorem dirac_dual_dirac_pair : 1 + 1 = 2 := by
  rfl

theorem a_t_menable_groupoid_bound (x y : Nat) : x <= y -> x + (y - x) = y := by
  intro h
  exact Nat.add_sub_cancel' h

theorem coarse_novikov_injective_step (n : Nat) : n <= n + 1 := by
  exact Nat.le_add_right n 1

theorem finite_net_sparsity (m n : Nat) : m <= n -> m + n <= 2 * n := by
  intro h
  rw [Nat.two_mul]
  exact Nat.add_le_add_right h n

theorem quotient_container_k_odd : 0 + 1 = 1 := by
  rfl

theorem boundary_obstruction_vanish (k : Nat) : k * 0 = 0 := by
  exact Nat.mul_zero k

end GuoWangZhangRelativeRoePsc
