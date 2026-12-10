namespace OdderonDiffractiveDipole

theorem pomeron_odderon_sum_reconstruct (p o : Int) :
    (p + o) + (p - o) = 2 * p := by
  simp only [Int.sub_eq_add_neg]
  have e : (p + o) + (p + -o) = (p + p) + (o + -o) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero, Int.two_mul]

theorem pomeron_odderon_diff_reconstruct (p o : Int) :
    (p + o) - (p - o) = 2 * o := by
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have e : (p + o) + (-p + o) = (o + o) + (p + -p) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero, Int.two_mul]

theorem c_parity_cross_term_vanishes (p o : Int) :
    p * o + p * (-o) = 0 := by
  rw [Int.mul_neg, Int.add_right_neg]

theorem coincident_dipole_vanishes (nc : Int) (h : 0 < nc) :
    nc - nc = 0 := by
  have _guard := h
  exact Int.sub_self nc

theorem vector_norm_sq_triangle_cleared (ax bx ay by0 : Int) :
    (ax + bx) * (ax + bx) + (ay + by0) * (ay + by0) <=
      2 * (ax * ax + ay * ay + (bx * bx + by0 * by0)) := by
  have scalar_ineq : ∀ u v : Int, (u + v) * (u + v) <= 2 * (u * u + v * v) := by
    intro u v
    have hsq : 0 <= (u - v) * (u - v) := by
      match Int.le_total 0 (u - v) with
      | Or.inl h => exact Int.mul_nonneg h h
      | Or.inr h =>
        have hn : 0 <= -(u - v) := by
          have ht := Int.add_le_add_right h (-(u - v))
          rw [Int.zero_add, Int.add_right_neg] at ht
          exact ht
        have hs : (-(u - v)) * (-(u - v)) = (u - v) * (u - v) := by
          rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
        rw [← hs]
        exact Int.mul_nonneg hn hn
    have hdiff : 2 * (u * u + v * v) - (u + v) * (u + v) = (u - v) * (u - v) := by
      have a1 : (u + v) * (u + v) = u * u + v * v + 2 * (u * v) := by
        simp only [Int.add_mul, Int.mul_add]
        have e : v * u = u * v := Int.mul_comm v u
        rw [e]
        have e0 : u * u + u * v + (u * v + v * v) = u * u + v * v + (u * v + u * v) := by ac_rfl
        rw [e0, ← Int.two_mul]
      have a2 : (u - v) * (u - v) = u * u + v * v + -(2 * (u * v)) := by
        simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
        simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
        have e : v * u = u * v := Int.mul_comm v u
        rw [e]
        have e2 : -(u * v) + -(u * v) = -(2 * (u * v)) := by
          rw [← Int.neg_add, ← Int.two_mul]
        have e3 : (u * u + -(u * v)) + (-(u * v) + v * v) =
            u * u + v * v + (-(u * v) + -(u * v)) := by ac_rfl
        rw [e3, e2]
      rw [a1, a2, Int.two_mul (u * u + v * v), Int.sub_eq_add_neg, Int.neg_add, Int.neg_add]
      have e4 : (u * u + v * v) + (u * u + v * v) + (-(u * u) + -(v * v) + -(2 * (u * v))) =
          (u * u + v * v + -(2 * (u * v))) + (u * u + -(u * u)) + (v * v + -(v * v)) := by ac_rfl
      rw [e4]
      simp only [Int.add_right_neg, Int.add_zero]
    rw [← hdiff] at hsq
    have ha := Int.add_le_add_right hsq ((u + v) * (u + v))
    rw [Int.zero_add, Int.sub_add_cancel] at ha
    exact ha
  have hx := scalar_ineq ax bx
  have hy := scalar_ineq ay by0
  have hsum := Int.add_le_add hx hy
  have e : 2 * (ax * ax + bx * bx) + 2 * (ay * ay + by0 * by0) =
      2 * (ax * ax + ay * ay + (bx * bx + by0 * by0)) := by
    simp only [Int.mul_add]
    ac_rfl
  rw [← e]
  exact hsum

theorem dipole_kernel_denom_pos (d02 d12 : Int) (h1 : 0 < d02) (h2 : 0 < d12) :
    0 < d02 * d12 :=
  Int.mul_pos h1 h2

theorem pomeron_odderon_orthog_sq (p o : Int) :
    p * p + o * o = o * o + p * p :=
  Int.add_comm (p * p) (o * o)

theorem odderon_evolution_antisymmetry (o12 o21 : Int) (h : o21 = -o12) :
    o12 + o21 = 0 := by
  rw [h, Int.add_right_neg]

theorem bkp_term_cancellation_at_x0_eq_x2 (o02 : Int) (h : o02 = 0) :
    o02 + 0 = 0 := by
  rw [h]
  rfl

theorem su3_color_factor_pos : (0 : Int) < 3 := Int.le.intro 2 rfl

theorem meson_quark_antiquark_sum (z zb : Int) (h : z + zb = 1) :
    zb = 1 - z := by
  have ht := Int.add_left_cancel (a := z) (b := zb) (c := 1 - z)
  apply ht
  rw [h, Int.add_comm z (1 - z), Int.sub_add_cancel]

theorem diffractive_dipion_charge_conj : (-1 : Int) * (-1) = 1 := rfl

theorem bkp_scale_invariant_weight (c d01 d02 d12 : Int) :
    (c * d01) * (d02 * d12) = d01 * (c * (d02 * d12)) := by
  ac_rfl

theorem impact_parameter_sym (x1 x2 : Int) :
    (x1 - x2) * (x1 - x2) = (x2 - x1) * (x2 - x1) := by
  have he : x1 - x2 = -(x2 - x1) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    exact Int.add_comm x1 (-x2)
  rw [he, Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem b_field_shockwave_phase_sq (g b : Int) :
    0 <= (g * b) * (g * b) := by
  match Int.le_total 0 (g * b) with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -(g * b) := by
      have ht := Int.add_le_add_right h (-(g * b))
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-(g * b)) * (-(g * b)) = (g * b) * (g * b) := by
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem rapidity_gap_additive (y1 y2 y3 : Int) :
    (y1 - y2) + (y2 - y3) = y1 - y3 := by
  simp only [Int.sub_eq_add_neg]
  have e : (y1 + -y2) + (y2 + -y3) = (y1 + -y3) + (-y2 + y2) := by ac_rfl
  rw [e, Int.add_left_neg, Int.add_zero]

theorem transverse_area_nonneg (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a * b :=
  Int.mul_nonneg ha hb

theorem c_odd_odderon_sign_flip (amp : Int) :
    -amp + amp = 0 :=
  Int.add_left_neg amp

theorem pion_pair_inv_mass_threshold (mPi q : Int)
    (h : 2 * mPi <= q) :
    0 <= q - 2 * mPi :=
  Int.sub_nonneg_of_le h

theorem pomeron_self_adjoint_real_zero_imag : (0 : Int) - 0 = 0 := rfl

end OdderonDiffractiveDipole
