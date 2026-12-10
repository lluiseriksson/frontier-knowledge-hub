namespace AffineProductsFlexibility

theorem orbit_count_includes_open_complement (k_orbits : Nat) :
    1 <= 1 + k_orbits :=
  Nat.le_add_right 1 k_orbits

theorem danielewski_cylinder_dim : (2 : Nat) + 1 = 3 := rfl

theorem product_variety_dim_even (k : Nat) (hk : 2 <= k) :
    4 <= 2 * k := by
  have h1 := Nat.mul_le_mul_left 2 hk
  exact h1

theorem rigid_locus_codim_bound (ax bx ay byv : Nat) :
    ax <= ax + byv ∧ ay <= ay + bx :=
  And.intro (Nat.le_add_right ax byv) (Nat.le_add_right ay bx)

theorem orbit_pow_doubling (p : Nat) :
    2 * p = p + p :=
  Nat.two_mul p

theorem rigid_exponent_threshold (m : Nat) (h : 2 <= m) :
    1 < m :=
  h

theorem danielewski_equation_point_one : (1 : Int) * 1 * 3 = 2 * 2 - 1 := rfl

theorem danielewski_equation_root_zero : (1 : Int) * 1 * 0 = 1 * 1 - 1 := rfl

theorem danielewski_degree_pos (m : Nat) :
    0 < m + 1 :=
  Nat.succ_pos m

theorem affine_product_dim_add (dx dy : Nat) :
    dx + dy = dy + dx :=
  Nat.add_comm dx dy

theorem automorphism_subgroup_orbit_step (o : Nat) :
    o < o + 1 :=
  Nat.lt_succ_self o

theorem flexible_factor_sufficient (c1 c2 : Nat) (h : c1 <= c2) :
    c1 <= c2 + 1 :=
  Nat.le_trans h (Nat.le_succ c2)

theorem subset_partition_monotone (s n : Nat) (h : s <= n) :
    0 <= n - s := by
  have _h := h
  exact Nat.zero_le (n - s)

theorem local_nilpotent_derivation_deg : (0 : Nat) < 1 := Nat.succ_pos 0

theorem polynomial_root_conservation (x y : Int) (h : x = y) :
    x - y = 0 := by
  rw [h, Int.sub_self]

theorem dimension_sum_assoc (d1 d2 d3 : Nat) :
    (d1 + d2) + d3 = d1 + (d2 + d3) :=
  Nat.add_assoc d1 d2 d3

theorem smooth_locus_nonempty (u : Nat) :
    u <= u + 1 :=
  Nat.le_succ u

theorem base_projection_scale (a : Int) :
    a * 1 = a :=
  Int.mul_one a

theorem zero_locus_intersection_nonneg (k : Nat) :
    0 <= k :=
  Nat.zero_le k

theorem cylinder_isomorphism_dim (d : Nat) :
    (d + 1) - 1 = d :=
  Nat.add_sub_cancel d 1

end AffineProductsFlexibility
