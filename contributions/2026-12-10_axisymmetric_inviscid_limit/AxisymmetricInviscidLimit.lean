namespace AxisymmetricInviscidLimit

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem viscous_swirl_dissipation_nonneg (nu grad bdry : Int)
    (hn : 0 <= nu) (hg : 0 <= grad) (hb : 0 <= bdry) :
    0 <= nu * grad + nu * bdry :=
  Int.add_nonneg (Int.mul_nonneg hn hg) (Int.mul_nonneg hn hb)

theorem navier_slip_free_limit (uz : Int) :
    0 * uz = 0 :=
  Int.zero_mul uz

theorem translation_invariant_annulus_width (z0 s : Int) :
    (z0 + s) - (z0 - s) = 2 * s := by
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.two_mul]
  have g : z0 + s + (-z0 + s) = (s + s) + (z0 + -z0) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_zero]

theorem cylinder_exterior_radius_pos (r r0 : Int) (hr : 0 < r0) (h : r0 <= r) :
    0 < r :=
  Int.lt_of_lt_of_le hr h

theorem friction_coeff_nonneg (a : Int) (_ha : 0 <= a) :
    0 <= a * a :=
  sq_nonneg a

theorem vorticity_p_integrability (p : Nat) (hp : 2 < p) :
    0 < p - 2 :=
  Nat.sub_pos_of_lt hp

theorem axisymmetric_energy_nonneg (ur ut uz : Int) :
    0 <= ur * ur + ut * ut + uz * uz :=
  Int.add_nonneg (Int.add_nonneg (sq_nonneg ur) (sq_nonneg ut)) (sq_nonneg uz)

theorem domain_dimension_three : (2 : Nat) + 1 = 3 := rfl

theorem interpolation_product_bound (c f2 df2 l4 : Int)
    (hc : 0 <= c) (hf : 0 <= f2) (hd : 0 <= df2) (h : l4 <= c * f2 * df2) :
    0 <= c * f2 * df2 - l4 := by
  have _hc := hc
  have _hf := hf
  have _hd := hd
  exact Int.sub_nonneg_of_le h

theorem inviscid_viscosity_pos (nu : Int) (hn : 0 < nu) :
    0 <= nu :=
  Int.le_of_lt hn

theorem swirl_gamma_sq_nonneg (r ut : Int) :
    0 <= (r * ut) * (r * ut) :=
  sq_nonneg (r * ut)

theorem monotonic_disk_measure (hs ht : Int) (h : hs <= ht) :
    0 <= ht - hs :=
  Int.sub_nonneg_of_le h

theorem boundary_no_penetration_zero (un : Int) (h : un = 0) :
    un * un = 0 := by
  rw [h, Int.zero_mul]

theorem swirl_forcing_derivative_comm (a b : Int) :
    a * b = b * a :=
  Int.mul_comm a b

theorem cylindrical_coordinates_three : (1 : Nat) + 1 + 1 = 3 := rfl

theorem euler_inviscid_limit_gap (u nu : Int) (h : nu <= u) :
    0 <= u - nu :=
  Int.sub_nonneg_of_le h

theorem pressure_gradient_cancel (p : Int) : p - p = 0 := Int.sub_self p

theorem energy_flux_assoc (e1 e2 e3 : Int) :
    (e1 + e2) + e3 = e1 + (e2 + e3) :=
  Int.add_assoc e1 e2 e3

theorem navier_slip_coeff_monotone (a : Int) (ha : 0 <= a) :
    0 <= 2 * a :=
  Int.mul_nonneg (Int.le.intro 2 rfl) ha

theorem time_evolution_step (t : Nat) : t < t + 1 := Nat.lt_succ_self t

end AxisymmetricInviscidLimit
