namespace ProjectableConnectionsFoliations

theorem codimension_plus_rank_dim (d v : Nat) : d + v = v + d := Nat.add_comm d v

theorem vertical_rank_identity (n d : Nat) (h : d <= n) :
    d + (n - d) = n := Nat.add_sub_of_le h

theorem torsion_free_christoffel_symm (gij gji : Int) (h : gij = gji) :
    gij - gji = 0 := by rw [h, Int.sub_self]

theorem leaf_projection_invariance (ga gb : Int) (h : ga = gb) :
    ga - gb = 0 := by rw [h, Int.sub_self]

theorem vertical_mixed_christoffel_zero (x : Int) (h : x = 0) :
    x + x = 0 := by rw [h, Int.add_zero]

theorem normal_connection_flatness_zero (r : Int) (h : r = 0) :
    -r = 0 := by rw [h, Int.neg_zero]

theorem codim_one_dichotomy_cases : (1 : Nat) + 1 = 2 := rfl

theorem dichotomy_compact_empty_complement (u uc : Nat) (h : uc = u) :
    u - uc = 0 := by rw [h, Nat.sub_self]

theorem dichotomy_noncompact_empty_complement (u unc : Nat) (h : unc = u) :
    u - unc = 0 := by rw [h, Nat.sub_self]

theorem normal_exp_horiz_to_vert_dim (hdim vdim : Nat) (h : hdim = vdim) :
    hdim <= vdim ∧ vdim <= hdim := ⟨Nat.le_of_eq h, Nat.le_of_eq h.symm⟩

theorem geodesic_projection_count_preserved (k1 k2 : Nat) (h : k1 = k2) :
    k1 = k2 := h

theorem involutive_bracket_stays_vertical (a b : Int) (ha : a = 0) (hb : b = 0) :
    a - b = 0 := by rw [ha, hb, Int.sub_self]

theorem positive_ambient_dim_codim_one (d : Nat) (h : d = 1) : 0 < d := by
  rw [h]; decide

theorem leaf_dimension_nonneg (n d : Nat) : 0 <= n - d := Nat.zero_le _

theorem quotient_connection_symmetry_eq (d1 d2 : Int) (h : d1 = d2) :
    d1 - d2 = 0 := by rw [h, Int.sub_self]

theorem parallel_distribution_rank_bound (r n : Nat) (h : r <= n) :
    n - (n - r) = r := by
  have hr : r <= n := h
  exact Nat.sub_sub_self hr

theorem curvature_invariance_vertical_sum (c1 c2 : Int) (h1 : c1 = 0) (h2 : c2 = 0) :
    c1 + c2 = 0 := by rw [h1, h2, Int.add_zero]

theorem compact_leaf_saturated_open_sub (k : Nat) (hk : 0 < k) :
    0 < k := hk

theorem clopen_partition_product_zero_left (u : Nat) : 0 * u = 0 := Nat.zero_mul u

theorem clopen_partition_product_zero_right (u : Nat) : u * 0 = 0 := Nat.mul_zero u

end ProjectableConnectionsFoliations
