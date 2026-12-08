namespace LocalTiltPopulationRobustness

/-- Integer tilt-weighted empirical loss `(1 + h) * ell`. -/
def tiltedLossVal (h ell : Int) : Int := (1 + h) * ell

/-- Integer stability difference on bounded perturbations. -/
def empiricalExcessGap (lnDiff lDiff : Int) : Int := lnDiff - lDiff

/-- Quadratic margin floor scaled by 8: `lam * r * r`. -/
def scaledQuadMargin (lam r : Int) : Int := lam * (r * r)

theorem polarization_sum_squares (f g : Int) :
    (f + g) * (f + g) = f * f + 2 * (f * g) + g * g := by
  rw [Int.add_mul f g (f + g), Int.mul_add f f g, Int.mul_add g f g]
  rw [Int.mul_comm g f, Int.add_assoc (f * f) (f * g) (f * g + g * g)]
  rw [← Int.add_assoc (f * g) (f * g) (g * g), ← Int.two_mul (f * g)]
  rw [← Int.add_assoc (f * f) (2 * (f * g)) (g * g)]

theorem polarization_product_exact (f g : Int) :
    2 * (f * g) = (f + g) * (f + g) - f * f - g * g := by
  rw [polarization_sum_squares f g]
  rw [Int.add_assoc (f * f) (2 * (f * g)) (g * g), Int.add_comm (2 * (f * g)) (g * g)]
  rw [← Int.add_assoc (f * f) (g * g) (2 * (f * g))]
  rw [Int.add_comm (f * f + g * g) (2 * (f * g))]
  rw [Int.sub_eq_add_neg (a := 2 * (f * g) + (f * f + g * g)) (b := f * f)]
  rw [Int.add_assoc (2 * (f * g)) (f * f + g * g) (-(f * f))]
  rw [Int.add_comm (f * f) (g * g), Int.add_assoc (g * g) (f * f) (-(f * f))]
  rw [Int.add_right_neg, Int.add_zero]
  rw [Int.sub_eq_add_neg (a := 2 * (f * g) + g * g) (b := g * g)]
  rw [Int.add_assoc (2 * (f * g)) (g * g) (-(g * g)), Int.add_right_neg, Int.add_zero]

theorem tiltedLoss_decomp (h ell : Int) :
    tiltedLossVal h ell = ell + h * ell := by
  dsimp [tiltedLossVal]
  rw [Int.add_mul 1 h ell, Int.one_mul]

theorem tiltedLoss_zero_tilt (ell : Int) : tiltedLossVal 0 ell = ell := by
  dsimp [tiltedLossVal]
  rw [Int.one_mul]

theorem tiltedLoss_diff_linear (h l1 l2 : Int) :
    tiltedLossVal h l1 - tiltedLossVal h l2 = (1 + h) * (l1 - l2) := by
  dsimp [tiltedLossVal]
  rw [← Int.mul_sub (1 + h) l1 l2]

theorem tiltedLoss_nonneg_weight {h : Int} (hb : -1 <= h) {ell : Int} (hl : 0 <= ell) :
    0 <= tiltedLossVal h ell := by
  dsimp [tiltedLossVal]
  have hw : 0 <= 1 + h := by
    have h1 := Int.add_le_add_left hb 1
    rw [Int.add_right_neg] at h1
    exact h1
  exact Int.mul_nonneg hw hl

theorem empirical_excess_split (ln1 ln2 l1 l2 : Int) :
    (ln1 - ln2) - (l1 - l2) = (ln1 - l1) - (ln2 - l2) := by
  rw [Int.sub_eq_add_neg (a := ln1 - ln2) (b := l1 - l2)]
  rw [Int.sub_eq_add_neg (a := ln1) (b := ln2), Int.sub_eq_add_neg (a := l1) (b := l2)]
  rw [Int.neg_add (a := l1) (b := -l2), Int.neg_neg]
  rw [Int.sub_eq_add_neg (a := ln1 - l1) (b := ln2 - l2)]
  rw [Int.sub_eq_add_neg (a := ln1) (b := l1), Int.sub_eq_add_neg (a := ln2) (b := l2)]
  rw [Int.neg_add (a := ln2) (b := -l2), Int.neg_neg]
  rw [Int.add_assoc ln1 (-ln2) (-l1 + l2), Int.add_comm (-ln2) (-l1 + l2)]
  rw [Int.add_assoc (-l1) l2 (-ln2), Int.add_comm l2 (-ln2)]
  rw [← Int.add_assoc ln1 (-l1) (-ln2 + l2)]

theorem scaledQuadMargin_nonneg {lam r : Int} (hl : 0 <= lam) :
    0 <= scaledQuadMargin lam r := by
  dsimp [scaledQuadMargin]
  have hsq : 0 <= r * r := by
    cases Int.le_total 0 r with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have h0 : 0 <= -r := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  exact Int.mul_nonneg hl hsq

theorem scaledQuadMargin_even_radius (lam r : Int) :
    scaledQuadMargin lam (-r) = scaledQuadMargin lam r := by
  dsimp [scaledQuadMargin]
  rw [Int.neg_mul_neg r r]

theorem empirical_stability_floor {lhs quad eps : Int}
    (hq : quad - eps <= lhs) (hm : 2 * eps <= quad) :
    eps <= lhs := by
  have hsub : eps <= quad - eps := by
    have h1 := Int.sub_le_sub_right hm eps
    rw [Int.two_mul, Int.add_sub_cancel] at h1
    exact h1
  exact Int.le_trans hsub hq

theorem sandwich_var_diag_nonneg (a b : Int) :
    0 <= (a + b) * (a + b) := by
  cases Int.le_total 0 (a + b) with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have h0 : 0 <= -(a + b) := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg h0 h0

theorem influence_linear_scale (k g : Int) :
    -(k * g) = k * (-g) := by
  rw [Int.mul_neg k g]

theorem gc_envelope_domination {val env : Int} (h : val <= env) (he : 0 <= env) :
    val <= 2 * env := by
  have h1 : env <= 2 * env := by
    rw [Int.two_mul]
    have hadd := Int.add_le_add_left he env
    rw [Int.add_zero] at hadd
    exact hadd
  exact Int.le_trans h h1

theorem bracketing_gap_shrinks {u1 l1 u2 l2 : Int} (hu : u2 <= u1) (hl : l1 <= l2) :
    u2 - l2 <= u1 - l1 := by
  exact Int.sub_le_sub hu hl

theorem interval_bracket_nonneg {l u : Int} (h : l <= u) : 0 <= u - l :=
  Int.sub_nonneg.mpr h

theorem sign_jump_bound_zero : (-1 : Int) - 1 = -2 := rfl

theorem tilt_radius_monotone {b1 b2 : Int} (h : b1 <= b2) :
    1 + b1 <= 1 + b2 := Int.add_le_add_left h 1

theorem double_diff_abs_zero (x : Int) : empiricalExcessGap x x = 0 := by
  dsimp [empiricalExcessGap]
  exact Int.sub_self x

theorem tensor_trilinear_symm_entry (t u v w : Int) :
    t * u * v * w = t * u * w * v := by
  rw [Int.mul_assoc (t * u) v w, Int.mul_comm v w, ← Int.mul_assoc (t * u) w v]

theorem hessian_pd_gap_strict {lam : Int} (hl : 0 < lam) {r : Int} (hr : 0 < r) :
    0 < scaledQuadMargin lam r := by
  dsimp [scaledQuadMargin]
  exact Int.mul_pos hl (Int.mul_pos hr hr)

end LocalTiltPopulationRobustness
