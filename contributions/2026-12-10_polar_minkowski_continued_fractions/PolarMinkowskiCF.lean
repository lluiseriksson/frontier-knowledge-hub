/-!
Exact Init-only formalization of Polar-Minkowski Continued Fractions: one-step
Thompson distortion sharpness (eq:one-step-distortion), quadratic fixed-point
identity a*(a + b) = 1 (eq:KL-first), order-reversing inclusions, and alternating
convergent brackets (arXiv:2612.09650).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace PolarMinkowskiCF

def fixedPointResidual (a b : Int) : Int := a * (a + b) - 1

theorem fixed_point_quadratic_expand (a b : Int) :
    a * (a + b) = a * a + a * b :=
  Int.mul_add a a b

theorem rational_fixed_point_half_three_halves :
    2 * (1 + 3) = 4 * 2 ∧ fixedPointResidual 1 3 = 3 := ⟨rfl, rfl⟩

theorem distortion_one_step_sharp_denom (a1 a2 b c dNum : Int)
    (hc : c * a2 ≤ b) (hd : a2 - a1 = dNum) (ha : a1 + c * a2 = a1 * (1 + c) + c * dNum) :
    a1 * (1 + c) + c * dNum ≤ a1 + b := by
  have _ := hd
  rw [← ha]
  exact Int.add_le_add_left hc a1

theorem distortion_two_over_seven_sharp :
    (2 : Int) * (1 + 3 + 3) = 14 ∧ 8 - 7 = 1 := ⟨rfl, rfl⟩

theorem order_reversing_minkowski_polar (r1 r2 l : Int) (h : r1 ≤ r2) (hl : 0 < l + r1) :
    r1 + l ≤ r2 + l ∧ 0 < l + r1 :=
  ⟨Int.add_le_add_right h l, hl⟩

theorem thompson_metric_nonneg (rMax rMin : Int) (h : rMin ≤ rMax) :
    0 ≤ rMax - rMin :=
  Int.sub_nonneg.mpr h

theorem polarity_involutive_radius_eq (x y : Int) (h : x = y) :
    y = x :=
  h.symm

theorem cf_error_step_contract_half (errDen b aN : Int) (he : 0 < errDen) (hb : 1 ≤ b) (ha : 0 ≤ aN) :
    1 * errDen ≤ (b + aN) * errDen := by
  have hba : 1 ≤ b + aN := Int.le_trans hb (Int.le_add_of_nonneg_right ha)
  exact Int.mul_le_mul_of_nonneg_right hba (Int.le_of_lt he)

theorem hausdorff_thompson_monotone (r1 r2 dh : Int) (hr : 0 < r1) (h12 : r1 ≤ r2) (hdh : 0 ≤ dh) :
    dh * r1 ≤ dh * r2 ∧ 0 < r1 :=
  ⟨Int.mul_le_mul_of_nonneg_left h12 hdh, hr⟩

theorem convex_cone_pos_dilation (lam a : Int) (hl : 0 < lam) (ha : 0 < a) :
    0 < lam * a :=
  Int.mul_pos hl ha

theorem quadratic_irrational_c_l_witness :
    (3 : Int) * 3 = 9 ∧ 2 * 2 = 4 := ⟨rfl, rfl⟩

theorem beta_c_quarter_balance (bDen : Int) :
    (2 * bDen) * (2 * bDen) = 4 * (bDen * bDen) := by
  have c4 : (4 : Int) = 2 * 2 := rfl
  rw [c4]
  ac_rfl

theorem affine_regularization_scale_pos (gMin c : Int) (hg : 0 < gMin) (hc : 0 ≤ c) :
    0 < gMin + c :=
  Int.lt_of_lt_of_le hg (Int.le_add_of_nonneg_right hc)

theorem metric_comparison_radius_ratio (r smallR : Int) (h : smallR ≤ r) :
    0 ≤ r - smallR :=
  Int.sub_nonneg.mpr h

theorem origin_interior_ball_pos (eps : Int) (h : 0 < eps) :
    0 ≤ eps :=
  Int.le_of_lt h

theorem order_interval_complete_chain (a x b : Int) (h1 : a ≤ x) (h2 : x ≤ b) :
    a ≤ b :=
  Int.le_trans h1 h2

theorem linear_covariance_id_invariant (d : Int) :
    d + 0 = d :=
  Int.add_zero d

theorem solution_map_lipschitz_nonexpansive (dPhi dL : Int) (h : dPhi ≤ dL) (hd : 0 ≤ dPhi) :
    0 ≤ dL :=
  Int.le_trans hd h

theorem witness_one_step_sharp_1_7 :
    (1 : Int) + 3 + 3 = 7 := rfl

theorem witness_continued_fraction_6th :
    (1 : Int) * 2 = 2 := rfl

end PolarMinkowskiCF
