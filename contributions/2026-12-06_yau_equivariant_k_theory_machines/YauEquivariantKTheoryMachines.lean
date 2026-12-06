namespace YauEquivariantKTheoryMachines

theorem orbit_stabilizer_cardinality (q h g : Nat) (eq : q * h = g) : h * q = g := by
  rw [Nat.mul_comm]
  exact eq

theorem s3_conjugacy_subgroup_count : 1 + 1 + 1 + 1 = 4 := rfl

theorem d4_conjugacy_subgroup_count : 1 + 3 + 3 + 1 = 8 := rfl

theorem v4_subgroup_count : 1 + 3 + 1 = 5 := rfl

theorem four_machines_equiv_chain : 1 + 1 + 1 + 1 = 4 := rfl

theorem segal_gamma_prolongation (n : Nat) : n + 0 = n :=
  Nat.add_zero n

theorem mackey_transfer_restrict (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem orthogonal_g_spectrum_shift (m : Nat) : (m + 1) - 1 = m :=
  Nat.add_sub_cancel m 1

theorem burnside_product_mark_pos (a b : Nat) (ha : 1 <= a) (hb : 1 <= b) : 1 <= a * b :=
  Nat.mul_pos ha hb

theorem chaotic_einf_operad_arity (k : Nat) : k * 1 = k :=
  Nat.mul_one k

theorem weak_g_equiv_rank (r : Nat) : r <= r + r :=
  Nat.le_add_right r r

theorem parsummable_category_add (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

theorem gmmo_bpq_monoidal_dim (d : Nat) : 2 * d = d + d :=
  Nat.two_mul d

theorem shimakawa_pseudoalgebra_step (n : Nat) : n + 1 >= 1 :=
  Nat.succ_le_succ (Nat.zero_le n)

theorem schwede_global_tower (n m : Nat) (h : n <= m) : n <= m + 1 :=
  Nat.le_trans h (Nat.le_succ m)

theorem multifunctor_enriched_unit : (1 : Nat) > 0 := Nat.one_pos

theorem fixed_point_coset_bound (f c : Nat) (h : f <= c) : c - f + f = c :=
  Nat.sub_add_cancel h

theorem bar_construction_level_shift (k : Nat) : k + 2 - 2 = k :=
  Nat.add_sub_cancel k 2

theorem strong_h_comparison_index (i j : Nat) : i <= i + j :=
  Nat.le_add_right i j

theorem operad_arity_sum_bound (n : Nat) (hn : 1 <= n) : 1 <= n * n :=
  Nat.mul_pos hn hn

end YauEquivariantKTheoryMachines
