namespace TransverseDrellYan

theorem mandelstam_sum_zero (s t u : Int) (h : t + u = -s) :
    s + t + u = 0 := by
  rw [Int.add_assoc, h, Int.add_right_neg]

theorem mandelstam_am_gm_cleared (t u : Int) :
    4 * (t * u) <= (t + u) * (t + u) := by
  have hsq : ∀ x : Int, 0 <= x * x := by
    intro x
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
  have hdiff : (t + u) * (t + u) - 4 * (t * u) = (t - u) * (t - u) := by
    have a1 : (t + u) * (t + u) = t * t + u * u + 2 * (t * u) := by
      simp only [Int.add_mul, Int.mul_add]
      have e : u * t = t * u := Int.mul_comm u t
      rw [e]
      have e0 : t * t + t * u + (t * u + u * u) =
          t * t + u * u + (t * u + t * u) := by ac_rfl
      rw [e0, ← Int.two_mul]
    have a2 : (t - u) * (t - u) = t * t + u * u + -(2 * (t * u)) := by
      simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
      simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      have e : u * t = t * u := Int.mul_comm u t
      rw [e]
      have e2 : -(t * u) + -(t * u) = -(2 * (t * u)) := by
        rw [← Int.neg_add, ← Int.two_mul]
      have e3 : (t * t + -(t * u)) + (-(t * u) + u * u) =
          t * t + u * u + (-(t * u) + -(t * u)) := by ac_rfl
      rw [e3, e2]
    rw [a1, a2, show (4 : Int) = 2 + 2 by rfl, Int.add_mul, Int.sub_eq_add_neg, Int.neg_add]
    have e4 : t * t + u * u + 2 * (t * u) + (-(2 * (t * u)) + -(2 * (t * u))) =
        (t * t + u * u + -(2 * (t * u))) + (2 * (t * u) + -(2 * (t * u))) := by ac_rfl
    rw [e4, Int.add_right_neg, Int.add_zero]
  have hs := hsq (t - u)
  rw [← hdiff] at hs
  have ha := Int.add_le_add_right hs (4 * (t * u))
  rw [Int.zero_add, Int.sub_add_cancel] at ha
  exact ha

theorem mandelstam_s_sq_bound (s t u : Int) (h : t + u = -s) :
    4 * (t * u) <= s * s := by
  have hm := mandelstam_am_gm_cleared t u
  rw [h, Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
  exact hm

theorem projector_trace_vanishes (lx ly : Int) :
    (2 * (lx * lx) - (lx * lx + ly * ly)) + (2 * (ly * ly) - (lx * lx + ly * ly)) = 0 := by
  rw [Int.two_mul, Int.two_mul]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have e : lx * lx + lx * lx + (-(lx * lx) + -(ly * ly)) +
      (ly * ly + ly * ly + (-(lx * lx) + -(ly * ly))) =
      (lx * lx + -(lx * lx)) + (lx * lx + -(lx * lx)) +
      (ly * ly + -(ly * ly)) + (ly * ly + -(ly * ly)) := by ac_rfl
  rw [e]
  simp only [Int.add_right_neg, Int.add_zero]

theorem transverse_projector_sym (ls1 ls2 s12 s tu : Int) :
    2 * ls1 * ls2 * s + tu * s12 = 2 * ls2 * ls1 * s + tu * s12 := by
  have e : 2 * ls1 * ls2 * s = 2 * ls2 * ls1 * s := by ac_rfl
  rw [e]

theorem nnlo_expansion_monotone (w0 w1 w2 a p : Int)
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (ha : 0 <= a) (hp : 0 <= p) :
    w0 * p * p <= w0 * p * p + a * w1 * p + a * a * w2 := by
  have t1 : 0 <= a * w1 * p := Int.mul_nonneg (Int.mul_nonneg ha hw1) hp
  have t2 : 0 <= a * a * w2 := Int.mul_nonneg (Int.mul_nonneg ha ha) hw2
  have t12 : 0 <= a * w1 * p + a * a * w2 := Int.add_nonneg t1 t2
  have hs := Int.add_le_add_left t12 (w0 * p * p)
  rw [Int.add_zero, ← Int.add_assoc] at hs
  exact hs

theorem transverse_spin_norm_sq : (0 : Int) * 0 - (1 * 1 + 0 * 0 + 0 * 0) = -1 := rfl

theorem dilepton_invariant_mass_pos (q0 qz : Int) (h : qz * qz < q0 * q0) :
    0 < q0 * q0 - qz * qz :=
  Int.sub_pos_of_lt h

theorem quark_momentum_fraction_prod (x1 x2 s : Int)
    (hx1 : 0 <= x1) (hx2 : 0 <= x2) (hs : 0 <= s) :
    0 <= x1 * x2 * s :=
  Int.mul_nonneg (Int.mul_nonneg hx1 hx2) hs

theorem hat_omega_nnlo_split (w0 w1 w2 : Int) :
    w0 + w1 + w2 - w0 = w1 + w2 := by
  rw [Int.add_assoc, Int.add_comm w0 (w1 + w2), Int.add_sub_cancel]

theorem master_integral_denom_pos (t1 u1 t2 u2 t u : Int)
    (h1 : 0 < t1) (h2 : 0 < u1) (h3 : 0 < t2) (h4 : 0 < u2) (h5 : 0 < t) (h6 : 0 < u) :
    0 < t1 * u1 * t2 * u2 * t * u :=
  Int.mul_pos (Int.mul_pos (Int.mul_pos (Int.mul_pos (Int.mul_pos h1 h2) h3) h4) h5) h6

theorem phase_space_conv_associative (dphiH dphiL wt : Int) :
    (dphiH * dphiL) * wt = dphiH * (dphiL * wt) :=
  Int.mul_assoc dphiH dphiL wt

theorem double_real_radiation_nonneg (sigmaVV sigmaRV sigmaRR : Int)
    (h1 : 0 <= sigmaVV) (h2 : 0 <= sigmaRV) (h3 : 0 <= sigmaRR) :
    0 <= sigmaVV + sigmaRV + sigmaRR :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem polarized_luminosity_comm (h1 h2 : Int) :
    h1 * h2 = h2 * h1 :=
  Int.mul_comm h1 h2

theorem rapidity_boost_invariant_diff (y1 y2 boost : Int) :
    (y1 + boost) - (y2 + boost) = y1 - y2 := by
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have e : y1 + boost + (-y2 + -boost) = (y1 + -y2) + (boost + -boost) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero]

theorem transverse_pt_nonneg (px py : Int) :
    0 <= px * px + py * py := by
  have hsq : ∀ x : Int, 0 <= x * x := by
    intro x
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
  exact Int.add_nonneg (hsq px) (hsq py)

theorem nlo_minus_lo_diff (nlo lo : Int) (h : lo <= nlo) :
    0 <= nlo - lo :=
  Int.sub_nonneg_of_le h

theorem spin_flip_sign_change (s1 s2 : Int) :
    (-s1) * s2 = -(s1 * s2) :=
  Int.neg_mul s1 s2

theorem double_spin_flip_invariant (s1 s2 : Int) :
    (-s1) * (-s2) = s1 * s2 := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem massless_dy_zero_mass_sq : (0 : Int) * 0 = 0 := rfl

end TransverseDrellYan
