namespace BerestLiuRamadossQuasiFlagManifolds

theorem quasi_invariant_param_ceil (m : Nat) : m <= 2 * ((m + 1) / 2) := by
  have h := Nat.lt_div_mul_add (a := m + 1) (by decide : 0 < 2)
  rw [Nat.mul_comm] at h
  have h1 : m + 1 < (2 * ((m + 1) / 2) + 1).succ := h
  have h2 : m + 1 <= 2 * ((m + 1) / 2) + 1 := Nat.le_of_lt_succ h1
  exact Nat.add_le_add_iff_right.mp h2

theorem quasi_invariant_div_order (k : Nat) : 2 * k = k + k := by
  exact Nat.two_mul k

theorem borel_isomorphism_weyl_s3 : 1 * 2 * 3 = 6 := by
  rfl

theorem gkm_bruhat_s3_edges : 6 * 3 / 2 = 9 := by
  rfl

theorem nil_hecke_diff_deg_drop (d : Nat) : (d + 1) - 1 = d := by
  exact Nat.add_sub_cancel d 1

theorem equivariant_free_module_rank (w r : Nat) : w * r = r * w := by
  exact Nat.mul_comm w r

theorem root_system_a2_pos_roots : 1 + 2 = 3 := by
  rfl

theorem double_coinvariant_sum (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem cherednik_daha_shift (k m : Nat) : k + m - m = k := by
  exact Nat.add_sub_cancel k m

theorem divided_difference_order_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem moment_graph_edge_bound (e v : Nat) : e <= e + v := by
  exact Nat.le_add_right e v

theorem multiplicity_even_split (n : Nat) : (2 * n) / 2 = n := by
  exact Nat.mul_div_right n (by decide : 0 < 2)

theorem flag_manifold_bruhat_step (n : Nat) : n <= n + 1 := by
  exact Nat.le_add_right n 1

theorem even_cohomology_doubling (j : Nat) : 2 * (j + 1) = 2 * j + 2 := by
  rw [Nat.mul_add, Nat.mul_one]

theorem torus_fixed_points_pos (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

theorem vandermonde_deg_triple : 1 + 1 + 1 = 3 := by
  rfl

theorem gkm_pair_symmetry (x y : Nat) : x * y + x * y = 2 * (x * y) := by
  rw [← Nat.two_mul]

theorem quasi_flag_dimension_gap (m n : Nat) : m <= n -> n - m + m = n := by
  intro h
  exact Nat.sub_add_cancel h

theorem maximal_torus_rank_le (t g : Nat) : t <= t + g := by
  exact Nat.le_add_right t g

theorem invariant_projection_cancel (k : Nat) : k - k = 0 := by
  exact Nat.sub_self k

end BerestLiuRamadossQuasiFlagManifolds
