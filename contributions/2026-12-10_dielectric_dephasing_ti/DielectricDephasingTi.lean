namespace DielectricDephasingTi

theorem rational_hyperbolic_pythagorean (r : Int) :
    (1 + r * r) * (1 + r * r) - (2 * r) * (2 * r) =
      (1 - r * r) * (1 - r * r) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.one_mul, Int.mul_one]
  have e2r : (2 * r) * (2 * r) = (r * r + r * r) + (r * r + r * r) := by
    rw [Int.two_mul r]
    simp only [Int.add_mul, Int.mul_add]
  rw [e2r, Int.neg_add, Int.neg_add]
  have e : 1 + r * r + (r * r + r * r * (r * r)) + (-(r * r) + -(r * r) + (-(r * r) + -(r * r))) =
      1 + -(r * r) + (-(r * r) + r * r * (r * r)) + (r * r + -(r * r)) + (r * r + -(r * r)) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem km_eigenvalue_product_one (c s : Int) :
    (c + s) * (c - s) = c * c - s * s := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
  simp only [Int.mul_neg]
  have cs : -(c * s) + s * c = 0 := by rw [Int.mul_comm s c, Int.add_left_neg]
  have e : c * c + s * c + (-(c * s) + -(s * s)) = (c * c + -(s * s)) + (-(c * s) + s * c) := by ac_rfl
  rw [e, cs, Int.add_zero]

theorem km_quadratic_form_sum_sq (c s v0 v1 : Int) :
    c * (v0 * v0 + v1 * v1) - 2 * s * (v0 * v1) =
      (c - s) * (v0 * v0 + v1 * v1) + s * ((v0 - v1) * (v0 - v1)) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  have m2 : 2 * s * (v0 * v1) = s * (v0 * v1) + s * (v0 * v1) := by
    rw [Int.two_mul s, Int.add_mul]
  have sv1 : s * (v1 * v0) = s * (v0 * v1) := by rw [Int.mul_comm v1 v0]
  rw [m2, sv1, Int.neg_add]
  have erhs : c * (v0 * v0) + -(s * (v0 * v0)) + (c * (v1 * v1) + -(s * (v1 * v1))) +
      (s * (v0 * v0) + -(s * (v0 * v1)) + (-(s * (v0 * v1)) + s * (v1 * v1))) =
      c * (v0 * v0) + c * (v1 * v1) + (-(s * (v0 * v1)) + -(s * (v0 * v1))) +
        ((-(s * (v0 * v0)) + s * (v0 * v0)) + (-(s * (v1 * v1)) + s * (v1 * v1))) := by ac_rfl
  have c_zero1 : -(s * (v0 * v0)) + s * (v0 * v0) = 0 := Int.add_left_neg (s * (v0 * v0))
  have c_zero2 : -(s * (v1 * v1)) + s * (v1 * v1) = 0 := Int.add_left_neg (s * (v1 * v1))
  rw [erhs, c_zero1, c_zero2, Int.add_zero, Int.add_zero]

theorem mobius_endpoint_zero (eps yl : Int) :
    eps * (yl + eps * 0) = eps * yl := by
  rw [Int.mul_zero, Int.add_zero]

theorem mobius_endpoint_one (eps yl : Int) :
    eps * (yl + eps * 1) = eps * (eps + yl * 1) := by
  rw [Int.mul_one, Int.mul_one, Int.add_comm yl eps]

theorem fdt_dissipation_nonneg (q e2 quad : Int)
    (hq : 0 <= q) (he : 0 <= e2) (hquad : 0 <= quad) :
    0 <= q * e2 * quad :=
  Int.mul_nonneg (Int.mul_nonneg hq he) hquad

theorem capacitance_ratio_a_pos (et eb em : Int)
    (ht : 0 <= et) (hb : 0 <= eb) (hm : 0 < em) :
    0 < et * eb + em * em := by
  have h1 : 0 <= et * eb := Int.mul_nonneg ht hb
  have h2 : 0 < em * em := Int.mul_pos hm hm
  exact Int.lt_of_lt_of_le h2 (by
    have t := Int.add_le_add_right h1 (em * em)
    rw [Int.zero_add] at t
    exact t)

theorem dielectric_loss_imaginary_pos (e2 : Int) (he : 1 <= e2) :
    0 < e2 :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) he

theorem top_bottom_symmetry_swap (yt yb : Int) (h : yt = yb) :
    yt - yb = 0 := by
  rw [h, Int.sub_self]

theorem coth_exceeds_csch (c s : Int) (h : s < c) :
    0 < c - s :=
  Int.sub_pos_of_lt h

theorem screen_wavevector_nonneg (q d : Int) (hq : 0 <= q) (hd : 0 <= d) :
    0 <= q * d :=
  Int.mul_nonneg hq hd

theorem polarizability_real_nonneg (chi : Int) (h : 0 <= chi) :
    0 <= chi + 0 := by
  rw [Int.add_zero]
  exact h

theorem bare_potential_denominator_pos (em et eb : Int)
    (hm : 0 < em) (htb : 0 < et + eb) :
    0 < em * (et + eb) :=
  Int.mul_pos hm htb

theorem bilayer_capacitance_add (c1 c2 : Int) :
    c1 + c2 = c2 + c1 :=
  Int.add_comm c1 c2

theorem zero_frequency_dc_limit : (1 : Int) + 0 = 1 := rfl

theorem reflection_coeff_unit_range (r : Int) (h1 : 0 <= r) (h2 : r <= 1) :
    r * r <= 1 := by
  have ht := Int.mul_le_mul h2 h2 h1 (Int.le_trans h1 h2)
  rw [Int.one_mul] at ht
  exact ht

theorem thickness_pos_film (d : Int) (hd : 1 <= d) :
    0 < d :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hd

theorem thermal_dephasing_rate_monotone (g1 g2 : Int) (h : g1 <= g2) :
    0 <= g2 - g1 :=
  Int.sub_nonneg_of_le h

theorem electron_charge_sq_pos : (1 : Nat) <= 2 * 2 := by
  decide

theorem zero_loss_real_permittivity : (0 : Int) * 1 = 0 := rfl

end DielectricDephasingTi
