namespace ElasticCurveDeformingSurface

theorem trapezoidal_weights_cleared_sum (n : Nat) :
    1 + 2 * n + 1 = 2 * (n + 1) := by
  have h1 : 1 + 2 * n + 1 = 2 * n + (1 + 1) := by ac_rfl
  rw [h1, Nat.mul_add, Nat.mul_one]

theorem adjoint_conservation_two_step (p0 p1 : Int) :
    (-p0) + (p0 - p1) + p1 = 0 := by
  rw [Int.sub_eq_add_neg]
  have z0 : (-p0) + p0 = 0 := by rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
  have z1 : (-p1) + p1 = 0 := by rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
  have har : ((-p0) + (p0 + -p1)) + p1 = ((-p0) + p0) + ((-p1) + p1) := by ac_rfl
  rw [har, z0, z1, Int.add_zero]

theorem laplacian_sum_three_points (q0 q1 q2 : Int) :
    (q0 - q1) + (2 * q1 - q0 - q2) + (q2 - q1) = 0 := by
  rw [Int.two_mul q1]
  repeat rw [Int.sub_eq_add_neg]
  have z0 : q0 + -q0 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have z1a : q1 + -q1 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have z2 : q2 + -q2 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har :
      ((q0 + -q1) + (((q1 + q1) + -q0) + -q2)) + (q2 + -q1) =
      (q0 + -q0) + ((q1 + -q1) + (q1 + -q1)) + (q2 + -q2) := by ac_rfl
  rw [har, z0, z1a, z2]
  repeat rw [Int.add_zero]

theorem spherical_tangent_projection_id (g u du : Int) (h : g = du - u * (du * u)) :
    g + u * (du * u) = du := by
  rw [h, Int.sub_add_cancel]

theorem elastic_energy_two_terms : (1 : Nat) + 1 = 2 := rfl

theorem srvt_energy_nonneg (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a + b := Int.add_nonneg ha hb

theorem dirichlet_fixed_endpoints_zero (e0 en : Int) (h0 : e0 = 0) (hn : en = 0) :
    e0 + en = 0 := by rw [h0, hn, Int.add_zero]

theorem unit_interval_grid_steps_pos (n : Nat) : 0 < n + 1 := Nat.succ_pos n

theorem two_optimization_problems_count : (1 : Nat) + 1 = 2 := rfl

theorem flag_manifold_pair_dims : (2 : Nat) < 3 := by decide

theorem path_straightening_descent (e_new e_old : Int) (h : e_new <= e_old) :
    0 <= e_old - e_new := Int.sub_nonneg.mpr h

theorem pullback_metric_symmetry (g1 g2 : Int) (h : g1 = g2) :
    g1 - g2 = 0 := by rw [h, Int.sub_self]

theorem trapezoidal_midpoint_weights_sum : (1 : Nat) + 1 = 2 := rfl

theorem discrete_curvature_sq_nonneg (h : Int) : 0 <= h * h := by
  cases Int.le_total 0 h with
  | inl hh => exact Int.mul_nonneg hh hh
  | inr hh =>
    have hn : 0 <= -h := by
      have h1 := Int.neg_le_neg hh
      rw [Int.neg_zero] at h1
      exact h1
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem boundary_weight_positive : (0 : Nat) < 1 := by decide

theorem adjoint_shift_index_count (m : Nat) (hm : 1 <= m) :
    (m - 1) + 1 = m := Nat.sub_add_cancel hm

theorem deformation_param_unit_interval : (0 : Int) <= 1 := by decide

theorem curve_param_unit_interval : (0 : Int) <= 1 := by decide

theorem sobolev_alpha_nonneg (as at_ : Int) (hs : 0 <= as) (ht : 0 <= at_) :
    0 <= as + at_ := Int.add_nonneg hs ht

theorem ambient_space_r3_dim : (1 : Nat) + 1 + 1 = 3 := rfl

end ElasticCurveDeformingSurface
