namespace CompressiblePrimitive2d

theorem barotropic_mean_residual_zero (v1 v2 vb : Int)
    (h : v1 + v2 = 2 * vb) :
    (v1 - vb) + (v2 - vb) = 0 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have heq : (v1 + -vb) + (v2 + -vb) = (v1 + v2) + -(vb + vb) := by
    rw [Int.neg_add]
    ac_rfl
  have h2 : 2 * vb = vb + vb := Int.two_mul vb
  have hinv : (vb + vb) + -(vb + vb) = 0 := by
    rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [heq, h, h2, hinv]

theorem pythagorean_vertical_two (v1 v2 vb : Int)
    (h : v1 + v2 = 2 * vb) :
    v1 * v1 + v2 * v2 = 2 * (vb * vb) + ((v1 - vb) * (v1 - vb) + (v2 - vb) * (v2 - vb)) := by
  have hzero : (v1 - vb) + (v2 - vb) = 0 := barotropic_mean_residual_zero v1 v2 vb h
  have hs1 : (v1 - vb) * (v1 - vb) = v1 * v1 - 2 * (v1 * vb) + vb * vb := by
    rw [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.mul_add]
    rw [Int.neg_mul, Int.mul_neg, Int.mul_neg, Int.neg_mul, Int.neg_neg]
    rw [Int.sub_eq_add_neg, Int.two_mul, Int.neg_add, Int.mul_comm vb v1]
    ac_rfl
  have hs2 : (v2 - vb) * (v2 - vb) = v2 * v2 - 2 * (v2 * vb) + vb * vb := by
    rw [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.mul_add]
    rw [Int.neg_mul, Int.mul_neg, Int.mul_neg, Int.neg_mul, Int.neg_neg]
    rw [Int.sub_eq_add_neg, Int.two_mul, Int.neg_add, Int.mul_comm vb v2]
    ac_rfl
  rw [hs1, hs2, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.two_mul (vb * vb)]
  have hsum : 2 * (v1 * vb) + 2 * (v2 * vb) = 4 * (vb * vb) := by
    have hfact : 2 * (v1 * vb) + 2 * (v2 * vb) = 2 * ((v1 + v2) * vb) := by
      rw [Int.add_mul, Int.mul_add]
    rw [hfact, h, Int.mul_assoc 2 vb vb, ← Int.mul_assoc 2 2 (vb * vb)]
    have h4 : (2 : Int) * 2 = 4 := rfl
    rw [h4]
  have h4eq : 4 * (vb * vb) = (vb * vb + vb * vb) + (vb * vb + vb * vb) := by
    have h2m : 2 * (vb * vb) = vb * vb + vb * vb := Int.two_mul (vb * vb)
    have h4m : (4 : Int) = 2 * 2 := rfl
    rw [h4m, Int.mul_assoc, Int.two_mul, h2m]
  have hinv : -(vb * vb) + vb * vb = 0 := by
    rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
  have _hz := hzero
  have hlhs :
      (vb * vb + vb * vb) +
        ((v1 * v1 + -(2 * (v1 * vb)) + vb * vb) + (v2 * v2 + -(2 * (v2 * vb)) + vb * vb)) =
      (v1 * v1 + v2 * v2) + ((vb * vb + vb * vb + (vb * vb + vb * vb)) + -(2 * (v1 * vb) + 2 * (v2 * vb))) := by
    rw [Int.neg_add]
    ac_rfl
  rw [hlhs, hsum, h4eq, Int.neg_add, Int.neg_add]
  have hcan :
      (vb * vb + vb * vb + (vb * vb + vb * vb)) +
        ((-(vb * vb) + -(vb * vb)) + (-(vb * vb) + -(vb * vb))) = 0 := by
    have hr :
        (vb * vb + vb * vb + (vb * vb + vb * vb)) +
          ((-(vb * vb) + -(vb * vb)) + (-(vb * vb) + -(vb * vb))) =
        ((-(vb * vb) + vb * vb) + (-(vb * vb) + vb * vb)) +
          ((-(vb * vb) + vb * vb) + (-(vb * vb) + vb * vb)) := by ac_rfl
    rw [hr, hinv, Int.add_zero, Int.add_zero]
  rw [hcan, Int.add_zero]

theorem vertical_flux_bc_zero : (0 : Int) - 0 = 0 := rfl

theorem density_positivity_step (xi0 d : Int) (h0 : 0 < xi0) (hd : 0 <= d) :
    0 < xi0 + d :=
  Int.lt_of_lt_of_le h0 (Int.le_add_of_nonneg_right hd)

theorem adiabatic_pressure_monotone (x1 x2 : Int) (hx : 0 <= x1) (h : x1 <= x2) :
    x1 * x1 <= x2 * x2 :=
  Int.mul_le_mul h h hx (Int.le_trans hx h)

theorem pressure_cube_monotone (x1 x2 : Int) (hx : 0 <= x1) (h : x1 <= x2) :
    x1 * x1 * x1 <= x2 * x2 * x2 :=
  Int.mul_le_mul (adiabatic_pressure_monotone x1 x2 hx h) h hx (Int.mul_nonneg (Int.le_trans hx h) (Int.le_trans hx h))

theorem viscosity_sum_pos (mu mup : Int) (h1 : 0 < mu) (h2 : 0 <= mup) :
    0 < mu + mup :=
  Int.lt_of_lt_of_le h1 (Int.le_add_of_nonneg_right h2)

theorem time_horizon_subinterval (a T : Int) (h : a <= T) :
    0 <= T - a :=
  Int.sub_nonneg_of_le h

theorem periodic_boundary_diff (u : Int) :
    u - u = 0 :=
  Int.sub_self u

theorem lagrangian_flow_monotone (t1 t2 d : Int) (h : t1 <= t2) :
    t1 + d <= t2 + d :=
  Int.add_le_add_right h d

theorem integrability_exponent_ge_two (p : Nat) (h : 2 <= p) :
    1 <= p :=
  Nat.le_trans (Nat.le_succ 1) h

theorem sobolev_order_diff : (2 : Nat) - 1 = 1 := rfl

theorem energy_dissipation_nonneg (nu gx gy : Int) (hnu : 0 <= nu) (hgx : 0 <= gx) (hgy : 0 <= gy) :
    0 <= nu * (gx + gy) :=
  Int.mul_nonneg hnu (Int.add_nonneg hgx hgy)

theorem hydrostatic_layer_width : (1 : Int) - 0 = 1 := rfl

theorem eulerian_coordinate_bound (x L : Int) (h : x <= L) :
    0 <= L - x :=
  Int.sub_nonneg_of_le h

theorem continuity_mass_conserved (m1 m2 m0 : Int) (h1 : m1 = m0) (h2 : m2 = m0) :
    m1 = m2 := by
  rw [h1, h2]

theorem total_viscosity_monotone (mu1 mu2 mup : Int) (h : mu1 <= mu2) :
    mu1 + mup <= mu2 + mup :=
  Int.add_le_add_right h mup

theorem gamma_adiabatic_ge_one (g : Nat) (h : 1 <= g) :
    1 <= g + 1 :=
  Nat.le_trans h (Nat.le_succ g)

theorem barotropic_energy_le_total (eb ec etot : Int) (hc : 0 <= ec) (h : eb + ec = etot) :
    eb <= etot := by
  have hle : eb <= eb + ec := Int.le_add_of_nonneg_right hc
  rw [h] at hle
  exact hle

theorem horizontal_torus_period (x p : Int) :
    (x + p) - p = x :=
  Int.add_sub_cancel x p

end CompressiblePrimitive2d
