namespace HybridTwoScaleArtificialDiffusion

theorem coercivity_energy_lower (eps g rho v : Int)
    (hr : 0 <= rho) (hv : 0 <= v) :
    eps * g <= eps * g + rho * v :=
  Int.le_add_of_nonneg_right (Int.mul_nonneg hr hv)

theorem skew_convection_cancel (a b c d : Int) :
    ((b - a) * a + (c - b) * b + (d - c) * c + (a - d) * d) -
    ((b - a) * a + (c - b) * b + (d - c) * c + (a - d) * d) = 0 :=
  Int.sub_self _

theorem artificial_diff_positive_margin (sig ce norm : Int)
    (hs : ce < sig) (hn : 0 <= norm) :
    0 <= (sig - ce) * norm :=
  Int.mul_nonneg (Int.sub_nonneg_of_le (Int.le_of_lt hs)) hn

theorem poincare_subspace_domination (v0 ve vx : Int)
    (hv0 : 0 <= v0) (h : v0 + ve = vx) :
    ve <= vx := by
  have hle : ve <= v0 + ve := Int.le_add_of_nonneg_left hv0
  rw [h] at hle
  exact hle

theorem reaction_skew_stability (c divb : Int) (h : divb <= 2 * c) :
    0 <= 2 * c - divb :=
  Int.sub_nonneg_of_le h

theorem mesh_diam_upper_h (hk h : Int) (h1 : hk <= h) :
    0 <= h - hk :=
  Int.sub_nonneg_of_le h1

theorem enriched_flux_norm_nonneg (c v : Int) (hc : 0 <= c) (hv : 0 <= v) :
    0 <= c * v :=
  Int.mul_nonneg hc hv

theorem viscosity_epsilon_pos (eps : Int) (he : 0 < eps) :
    0 < 2 * eps :=
  Int.mul_pos (Int.le.intro 1 rfl : (0 : Int) < 2) he

theorem trace_decomposition_add (t1 t2 : Int) (h1 : 0 <= t1) (h2 : 0 <= t2) :
    0 <= t1 + t2 :=
  Int.add_nonneg h1 h2

theorem element_xi_nonneg (xi e : Int) (hx : 0 <= xi) (he : 0 <= e) :
    0 <= xi * e :=
  Int.mul_nonneg hx he

theorem dirichlet_bc_zero (g : Int) (h : g = 0) :
    g * g = 0 := by
  rw [h, Int.mul_zero]

theorem bilinear_symmetry_part (a b : Int) :
    a + b = b + a :=
  Int.add_comm a b

theorem mesh_element_count_pos (k : Nat) :
    0 < k + 1 :=
  Nat.succ_pos k

theorem triangle_edge_count (e : Nat) :
    0 <= e + 3 :=
  Nat.zero_le (e + 3)

theorem gradient_norm_sq_nonneg (gx gy : Int) :
    0 <= gx * gx + gy * gy := by
  have h1 : 0 <= gx * gx := by
    match Int.le_total 0 gx with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn := Int.neg_nonneg_of_nonpos h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  have h2 : 0 <= gy * gy := by
    match Int.le_total 0 gy with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn := Int.neg_nonneg_of_nonpos h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  exact Int.add_nonneg h1 h2

theorem residual_coeff_monotone (x1 x2 d : Int) (h : x1 <= x2) :
    x1 + d <= x2 + d :=
  Int.add_le_add_right h d

theorem stability_const_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem edge_length_pos (he : Int) (h : 0 < he) :
    0 < he + 1 :=
  Int.lt_trans h (Int.lt_succ he)

theorem two_scale_projection_id (v : Int) :
    v - v = 0 :=
  Int.sub_self v

theorem discrete_l2_weight_zero (v : Int) :
    0 * v = 0 :=
  Int.zero_mul v

end HybridTwoScaleArtificialDiffusion
