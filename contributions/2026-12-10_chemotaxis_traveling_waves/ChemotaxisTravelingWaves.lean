namespace ChemotaxisTravelingWaves

theorem mass_balance_asymptotic_invariant (bm bp delta np nm : Int)
    (h : bm - bp = delta * (np - nm)) :
    bm + delta * nm = bp + delta * np := by
  have hr : delta * (np - nm) = delta * np - delta * nm := Int.mul_sub delta np nm
  rw [hr] at h
  have h1 := congrArg (fun x => x + (bp + delta * nm)) h
  have hl : bm - bp + (bp + delta * nm) = bm + delta * nm := by
    simp only [Int.sub_eq_add_neg]
    have g : bm + -bp + (bp + delta * nm) = bm + delta * nm + (-bp + bp) := by ac_rfl
    rw [g, Int.add_left_neg, Int.add_zero]
  have hrr : delta * np - delta * nm + (bp + delta * nm) = bp + delta * np := by
    simp only [Int.sub_eq_add_neg]
    have g : delta * np + -(delta * nm) + (bp + delta * nm) = bp + delta * np + (delta * nm + -(delta * nm)) := by ac_rfl
    rw [g, Int.add_right_neg, Int.add_zero]
  rw [hl, hrr] at h1
  exact h1

theorem trophotaxis_endpoint_limit (delta np bm : Int) (h : bm = delta * np) :
    bm + delta * 0 = 0 + delta * np := by
  rw [Int.mul_zero, Int.add_zero, Int.zero_add, h]

theorem flux_telescoping_vanishes (j0 j1 j2 j3 : Int) (h : j3 = j0) :
    (j1 - j0) + (j2 - j1) + (j3 - j2) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have g : j1 + -j0 + (j2 + -j1) + (j3 + -j2) = j3 + -j0 + ((j1 + -j1) + (j2 + -j2)) := by ac_rfl
  rw [g]
  simp only [Int.add_right_neg, Int.add_zero, h]

theorem resource_positivity_preserved (n : Int) (hn : 0 < n) :
    0 < n * n :=
  Int.mul_pos hn hn

theorem degenerate_diffusion_transform_pos (db b : Int) (hd : 0 < db) (hb : 0 < b) :
    0 < db * b :=
  Int.mul_pos hd hb

theorem minimum_wave_speed_bound (c cstar : Int) (h : cstar <= c) :
    0 <= c - cstar :=
  Int.sub_nonneg_of_le h

theorem equilibrium_e0_at_origin : (0 : Int) + 0 = 0 := rfl

theorem resource_consumption_monotone (g b c : Int) (hg : 0 <= g) (hb : 0 <= b) (hc : 0 < c) :
    0 <= c * (g * b) :=
  Int.mul_nonneg (Int.le_of_lt hc) (Int.mul_nonneg hg hb)

theorem chemotaxis_sensitivity_balance (chi grad_n d_b b : Int) :
    d_b * b - chi * grad_n = d_b * b + -(chi * grad_n) :=
  Int.sub_eq_add_neg

theorem moving_coordinate_shift (x c t : Int) :
    x - c * t + c * t = x :=
  Int.sub_add_cancel x (c * t)

theorem population_growth_yield_nonneg (delta g b : Int)
    (hd : 0 <= delta) (hg : 0 <= g) (hb : 0 <= b) :
    0 <= delta * (g * b) :=
  Int.mul_nonneg hd (Int.mul_nonneg hg hb)

theorem nutrient_depletion_gap (np n : Int) (h : n <= np) :
    0 <= np - n :=
  Int.sub_nonneg_of_le h

theorem hyperbolic_eigenvalue_product (l1 l2 det : Int) (h : l1 * l2 = det) (hneg : det < 0) :
    l1 * l2 < 0 := by
  rw [h]
  exact hneg

theorem center_manifold_zero_mode (l1 : Int) :
    0 * l1 = 0 :=
  Int.zero_mul l1

theorem traveling_wave_monotonicity (n1 n2 n3 : Int) (h1 : n1 <= n2) (h2 : n2 <= n3) :
    n1 <= n3 :=
  Int.le_trans h1 h2

theorem diffusion_coefficient_vanishes_at_zero (a : Int) :
    a * 0 = 0 :=
  Int.mul_zero a

theorem discrete_mass_step_conservation (b1 b0 db : Int) (h : b1 - b0 = db) :
    b1 = db + b0 := by
  rw [<- h, Int.sub_add_cancel]

theorem cell_flux_polarity (b1 b2 db : Int) (h : 0 <= db) (hb : b1 <= b2) :
    db * b1 <= db * b2 :=
  Int.mul_le_mul_of_nonneg_left hb h

theorem boundary_decay_nonneg (b : Int) (hb : 0 <= b) :
    0 <= 2 * b :=
  Int.mul_nonneg (Int.le.intro 2 rfl) hb

theorem spatial_dim_pos (d : Nat) : 0 < d + 1 := Nat.zero_lt_succ d

end ChemotaxisTravelingWaves
