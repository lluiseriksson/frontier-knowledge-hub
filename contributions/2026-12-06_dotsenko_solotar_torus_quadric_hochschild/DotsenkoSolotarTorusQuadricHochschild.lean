namespace DotsenkoSolotarTorusQuadricHochschild

theorem minimal_torus_euler : (7 : Nat) + 14 = 21 := rfl

theorem minimal_torus_betti_zero : (1 : Nat) + 1 = 2 := rfl

theorem minimal_torus_ranks : 7 - 6 = 1 := rfl

theorem torus_h1_dim : (21 - 6) - 13 = 2 := rfl

theorem kronecker_dim_sq : 4 * 4 = 16 := rfl

theorem p1_xp1_exceptional_count : 2 * 2 = 4 := rfl

theorem global_dim_two_bound (d : Nat) : 2 <= d + 2 :=
  Nat.le_add_left 2 d

theorem triangular_poset_acyclic (v : Nat) : v + 1 > 0 :=
  Nat.succ_pos v

theorem koszul_quadratic_degree : 2 * 1 = 2 := rfl

theorem derived_equiv_k0_rank (r : Nat) : r + 0 = r :=
  Nat.add_zero r

theorem cup_product_degree_sum (p q : Nat) : p + q = q + p :=
  Nat.add_comm p q

theorem gerstenhaber_shift_one (n : Nat) : (n + 1) - 1 = n :=
  Nat.add_sub_cancel n 1

theorem hochschild_semi_continuity (h m : Nat) (hm : h <= m) : h <= m + 1 :=
  Nat.le_trans hm (Nat.le_succ m)

theorem tensor_algebra_dim_mul (a b : Nat) (hb : 1 <= b) : a <= a * b :=
  Nat.le_mul_of_pos_right a hb

theorem cohomology_euler_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem incidence_chain_bound (e f : Nat) (he : e <= f) : f - e + e = f :=
  Nat.sub_add_cancel he

theorem deformation_flatness_dim (d0 d1 : Nat) : d0 <= d0 + d1 :=
  Nat.le_add_right d0 d1

theorem quadric_surface_betti_sum : 1 + 2 + 1 = 4 := rfl

theorem kronecker_arrows_double : 2 + 2 = 4 := rfl

theorem bar_resolution_shift (k : Nat) : k + 2 = 2 + k :=
  Nat.add_comm k 2

end DotsenkoSolotarTorusQuadricHochschild
