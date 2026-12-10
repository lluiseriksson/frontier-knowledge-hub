namespace QuarticGaugeCouplings

theorem sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -x := by
      have ht := Int.add_le_add_right h (-x)
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-x) * (-x) = x * x := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem aqgc_quadratic_sos_identity (z1 z2 : Int) :
    3 * (48 * (z1 * z1) + 40 * (z1 * z2) + 11 * (z2 * z2)) =
    (12 * z1 + 5 * z2) * (12 * z1 + 5 * z2) + 8 * (z2 * z2) := by
  have hL : 3 * (48 * (z1 * z1) + 40 * (z1 * z2) + 11 * (z2 * z2)) =
      144 * (z1 * z1) + 120 * (z1 * z2) + 33 * (z2 * z2) := by
    simp only [Int.mul_add, ← Int.mul_assoc]
    rfl
  have hR : (12 * z1 + 5 * z2) * (12 * z1 + 5 * z2) + 8 * (z2 * z2) =
      144 * (z1 * z1) + 120 * (z1 * z2) + 33 * (z2 * z2) := by
    simp only [Int.add_mul, Int.mul_add]
    have ha : (12 * z1) * (12 * z1) = 144 * (z1 * z1) := by
      rw [show (144 : Int) = 12 * 12 by rfl]
      ac_rfl
    have hb : (12 * z1) * (5 * z2) + (5 * z2) * (12 * z1) = 120 * (z1 * z2) := by
      have h1 : (12 * z1) * (5 * z2) = 60 * (z1 * z2) := by
        rw [show (60 : Int) = 12 * 5 by rfl]
        ac_rfl
      have h2 : (5 * z2) * (12 * z1) = 60 * (z1 * z2) := by
        rw [show (60 : Int) = 5 * 12 by rfl]
        ac_rfl
      rw [h1, h2, ← Int.add_mul]
      rfl
    have hc : (5 * z2) * (5 * z2) + 8 * (z2 * z2) = 33 * (z2 * z2) := by
      have h1 : (5 * z2) * (5 * z2) = 25 * (z2 * z2) := by
        rw [show (25 : Int) = 5 * 5 by rfl]
        ac_rfl
      rw [h1, ← Int.add_mul]
      rfl
    have hA : (12 * z1) * (12 * z1) + (5 * z2) * (12 * z1) +
        ((12 * z1) * (5 * z2) + (5 * z2) * (5 * z2)) + 8 * (z2 * z2) =
        (12 * z1) * (12 * z1) + ((12 * z1) * (5 * z2) + (5 * z2) * (12 * z1)) +
        ((5 * z2) * (5 * z2) + 8 * (z2 * z2)) := by ac_rfl
    rw [hA, ha, hb, hc]
  rw [hL, hR]

theorem aqgc_quadratic_scaled_nonneg (z1 z2 : Int) :
    0 <= 3 * (48 * (z1 * z1) + 40 * (z1 * z2) + 11 * (z2 * z2)) := by
  rw [aqgc_quadratic_sos_identity]
  exact Int.add_nonneg (sq_nonneg _) (Int.mul_nonneg (Int.natCast_nonneg 8) (sq_nonneg z2))

theorem mandelstam_factor_identity (s t : Int) :
    2 * (s * s + t * t + s * t) = s * s + t * t + (s + t) * (s + t) := by
  have hL : 2 * (s * s + t * t + s * t) =
      (s * s + s * s) + (t * t + t * t) + (s * t + s * t) := by
    rw [Int.two_mul, Int.add_assoc]
    ac_rfl
  have hR : s * s + t * t + (s + t) * (s + t) =
      (s * s + s * s) + (t * t + t * t) + (s * t + s * t) := by
    simp only [Int.add_mul, Int.mul_add]
    ac_rfl
  rw [hL, hR]

theorem mandelstam_factor_double_nonneg (s t : Int) :
    0 <= 2 * (s * s + t * t + s * t) := by
  rw [mandelstam_factor_identity]
  exact Int.add_nonneg (Int.add_nonneg (sq_nonneg s) (sq_nonneg t)) (sq_nonneg (s + t))

theorem weinberg_pythagorean_check : (4 : Int) * 4 + 3 * 3 = 5 * 5 := rfl

theorem eft_coupling_scaling_symmetry (cw4 f lam4 zeta : Int)
    (h : zeta * lam4 = cw4 * f) :
    lam4 * zeta = f * cw4 := by
  rw [Int.mul_comm lam4 zeta, Int.mul_comm f cw4]
  exact h

theorem cross_section_prefactor_nonneg (mFactor qForm : Int)
    (_hm : 0 <= mFactor) (hq : 0 <= qForm) :
    0 <= (mFactor * mFactor) * qForm :=
  Int.mul_nonneg (sq_nonneg mFactor) hq

theorem mandelstam_sum_constraint (s t u : Int) (h : s + t + u = 0) :
    s + t = -u := by
  have h1 : s + t = (s + t + u) - u := by
    simp only [Int.sub_eq_add_neg, Int.add_assoc, Int.add_right_neg, Int.add_zero]
  rw [h1, h, Int.zero_sub]

theorem quartic_dim8_exponent_check : (4 : Nat) + 4 = 8 := rfl

theorem neutral_boson_pair_count : (2 : Nat) + 2 = 4 := rfl

theorem t8_operator_trace_sq_nonneg (f2 : Int) :
    0 <= f2 * f2 :=
  sq_nonneg f2

theorem aqgc_discriminant_negative : (40 : Int) * 40 < 4 * 48 * 11 :=
  Int.le.intro 511 rfl

theorem mixing_angle_unit_bound (cw2 sw2 : Int) (hc : 0 <= cw2) (hs : 0 <= sw2)
    (h : cw2 + sw2 = 1) :
    cw2 <= 1 := by
  apply Int.le_of_sub_nonneg
  rw [← h]
  have hd : (cw2 + sw2) - cw2 = sw2 + (cw2 + -cw2) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  rw [hd, Int.add_right_neg, Int.add_zero]
  have _guard := hc
  exact hs

theorem lumi_event_bound_monotone (lumi xsec1 xsec2 : Int)
    (hl : 0 <= lumi) (hx : xsec1 <= xsec2) :
    lumi * xsec1 <= lumi * xsec2 :=
  Int.mul_le_mul_of_nonneg_left hx hl

theorem lambda_scale_quartic_positive (lam : Nat) (h : 1 <= lam) :
    1 <= lam * lam * lam * lam :=
  Nat.mul_le_mul (Nat.mul_le_mul (Nat.mul_le_mul h h) h) h

theorem forward_backward_symmetry_t_u (s t : Int) :
    s * s + t * t + s * t = t * t + s * s + t * s := by
  ac_rfl

theorem p_pb_atomic_charge_gap : (82 : Nat) * 1 <= 82 * 82 :=
  Nat.mul_le_mul_left 82 (Nat.le_add_right 1 81)

theorem coupling_sign_flip_invariance (z1 z2 : Int) :
    48 * ((-z1) * (-z1)) + 40 * ((-z1) * (-z2)) + 11 * ((-z2) * (-z2)) =
    48 * (z1 * z1) + 40 * (z1 * z2) + 11 * (z2 * z2) := by
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem sensitivity_bound_tightening (bOld bNew : Int) (h : bNew <= bOld) :
    0 <= bOld - bNew :=
  Int.sub_nonneg_of_le h

end QuarticGaugeCouplings
