-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace OneSidedApCalderonZygmund

def holderDualNum (p : Int) : Int := p

def holderDualDen (p : Int) : Int := p - 1

theorem holder_exponent_identity (p : Int) :
    holderDualDen p + 1 = holderDualNum p := by
  unfold holderDualDen holderDualNum
  exact Int.sub_add_cancel p 1

theorem holder_self_dual_p2 :
    holderDualNum 2 = 2 ∧ holderDualDen 2 = 1 := by
  decide

def a2TwoPtProduct (w1 w2 : Int) : Int := (w1 + w2) * (w1 + w2)

theorem a2_cs_gap_identity (w1 w2 : Int) :
    a2TwoPtProduct w1 w2 - 4 * w1 * w2 = (w1 - w2) * (w1 - w2) := by
  unfold a2TwoPtProduct
  have hL : (w1 + w2) * (w1 + w2) = w1 * w1 + w2 * w2 + (w1 * w2 + w1 * w2) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm w2 w1]
    simp only [Int.add_assoc, Int.add_left_comm, Int.add_comm]
  have h4 : 4 * w1 * w2 = (w1 * w2 + w1 * w2) + (w1 * w2 + w1 * w2) := by
    have hf : (4 : Int) = 2 + 2 := by decide
    rw [hf, Int.add_mul, Int.add_mul, Int.mul_assoc 2 w1 w2, Int.two_mul (w1 * w2)]
  have hR : (w1 - w2) * (w1 - w2) = w1 * w1 + w2 * w2 - (w1 * w2 + w1 * w2) := by
    have s : w1 - w2 = w1 + -w2 := Int.sub_eq_add_neg
    have hsq : (-w2) * (-w2) = w2 * w2 := Int.neg_mul_neg w2 w2
    rw [s, Int.add_mul, Int.mul_add, Int.mul_add, hsq, Int.neg_mul, Int.mul_neg, Int.mul_comm w2 w1]
    have sa : w1 * w1 + w2 * w2 - (w1 * w2 + w1 * w2) = w1 * w1 + w2 * w2 + -(w1 * w2 + w1 * w2) := Int.sub_eq_add_neg
    have na : -(w1 * w2 + w1 * w2) = -(w1 * w2) + -(w1 * w2) := Int.neg_add
    rw [sa, na]
    simp only [Int.add_assoc, Int.add_left_comm, Int.add_comm]
  rw [hL, h4, hR]
  have hs1 : ((w1 * w1 + w2 * w2) + (w1 * w2 + w1 * w2)) -
      ((w1 * w2 + w1 * w2) + (w1 * w2 + w1 * w2)) =
      (w1 * w1 + w2 * w2) - (w1 * w2 + w1 * w2) := by
    have a1 : ∀ x y z : Int, (x + y) - (z + y) = x - z := by
      intro x y z
      have e1 : (x + y) - (z + y) = (x + y) + -(z + y) := Int.sub_eq_add_neg
      have e2 : x - z = x + -z := Int.sub_eq_add_neg
      have e3 : -(z + y) = -z + -y := Int.neg_add
      rw [e1, e2, e3, Int.add_assoc, Int.add_left_comm y (-z) (-y),
        Int.add_right_neg, Int.add_zero]
    exact a1 (w1 * w1 + w2 * w2) (w1 * w2 + w1 * w2) (w1 * w2 + w1 * w2)
  exact hs1

theorem a2_characteristic_ge_one (w1 w2 : Int) :
    4 * w1 * w2 <= a2TwoPtProduct w1 w2 := by
  have sq_nonneg : ∀ t : Int, 0 <= t * t := by
    intro t
    cases Int.le_total 0 t with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
        have hn : 0 <= -t := Int.neg_nonneg_of_nonpos h
        have hsq : (-t) * (-t) = t * t := Int.neg_mul_neg t t
        rw [← hsq]
        exact Int.mul_nonneg hn hn
  exact Int.sub_nonneg.mp (by rw [a2_cs_gap_identity w1 w2]; exact sq_nonneg (w1 - w2))

theorem a2_equality_for_constant_weight (w : Int) :
    a2TwoPtProduct w w = 4 * w * w := by
  have h := a2_cs_gap_identity w w
  rw [Int.sub_self, Int.mul_zero] at h
  exact Int.sub_eq_zero.mp h

def carlesonSlack (cMu mu sumA : Int) : Int := cMu * mu - sumA

theorem carleson_packing_additivity (cMu m1 m2 a1 a2 : Int) :
    carlesonSlack cMu (m1 + m2) (a1 + a2) = carlesonSlack cMu m1 a1 + carlesonSlack cMu m2 a2 := by
  unfold carlesonSlack
  rw [Int.mul_add]
  have h1 : (cMu * m1 + cMu * m2) - (a1 + a2) = (cMu * m1 + cMu * m2) + -(a1 + a2) := Int.sub_eq_add_neg
  have h2 : cMu * m1 - a1 = cMu * m1 + -a1 := Int.sub_eq_add_neg
  have h3 : cMu * m2 - a2 = cMu * m2 + -a2 := Int.sub_eq_add_neg
  rw [h1, h2, h3, Int.neg_add]
  simp only [Int.add_assoc, Int.add_left_comm]

theorem carleson_packing_nonneg (cMu m1 m2 a1 a2 : Int)
    (h1 : a1 <= cMu * m1) (h2 : a2 <= cMu * m2) :
    0 <= carlesonSlack cMu (m1 + m2) (a1 + a2) := by
  rw [carleson_packing_additivity]
  exact Int.add_nonneg (Int.sub_nonneg.mpr h1) (Int.sub_nonneg.mpr h2)

theorem carleson_monotone_constant (c1 c2 mu sumA : Int)
    (hc : c1 <= c2) (hm : 0 <= mu) :
    carlesonSlack c1 mu sumA <= carlesonSlack c2 mu sumA := by
  unfold carlesonSlack
  have hm_le : c1 * mu <= c2 * mu := Int.mul_le_mul_of_nonneg_right hc hm
  have e1 : c1 * mu - sumA = c1 * mu + -sumA := Int.sub_eq_add_neg
  have e2 : c2 * mu - sumA = c2 * mu + -sumA := Int.sub_eq_add_neg
  rw [e1, e2]
  exact Int.add_le_add_right hm_le (-sumA)

def czKernelBound (ck dist kAbs : Int) : Int := ck - kAbs * dist

theorem cz_size_condition_nonneg (ck dist kAbs : Int) (h : kAbs * dist <= ck) :
    0 <= czKernelBound ck dist kAbs := Int.sub_nonneg.mpr h

theorem cz_scaling_invariance (ck dist kAbs s : Int) (hs : 0 <= s) (h : kAbs * dist <= ck) :
    s * (kAbs * dist) <= s * ck :=
  Int.mul_le_mul_of_nonneg_left h hs

def mixedWeightBound (ap bs bw : Int) : Int := ap * (bs + bw)

theorem mixed_bound_additive (ap bs bw : Int) :
    mixedWeightBound ap bs bw = ap * bs + ap * bw :=
  Int.mul_add ap bs bw

theorem mixed_bound_nonneg (ap bs bw : Int) (ha : 0 <= ap) (hbs : 0 <= bs) (hbw : 0 <= bw) :
    0 <= mixedWeightBound ap bs bw :=
  Int.mul_nonneg ha (Int.add_nonneg hbs hbw)

theorem mixed_bound_monotone (a1 a2 b1 b2 s1 s2 : Int)
    (ha0 : 0 <= a1) (ha : a1 <= a2) (hb0 : 0 <= b1) (hs0 : 0 <= s1) (hb : b1 <= b2) (hs : s1 <= s2) :
    mixedWeightBound a1 b1 s1 <= mixedWeightBound a2 b2 s2 := by
  unfold mixedWeightBound
  have h1 := Int.mul_le_mul_of_nonneg_left (Int.add_le_add hb hs) ha0
  have hsum2 : 0 <= b2 + s2 := Int.add_nonneg (Int.le_trans hb0 hb) (Int.le_trans hs0 hs)
  have h2 := Int.mul_le_mul_of_nonneg_right ha hsum2
  exact Int.le_trans h1 h2

theorem upward_interval_monotone (x1 x2 y : Int) (h12 : x1 <= x2) (h2y : x2 <= y) :
    x1 <= y := Int.le_trans h12 h2y

def oneSidedHardyStep (a b t : Int) : Int := (b + t) - (a + t)

theorem shift_preserves_interval_length (a b t : Int) :
    oneSidedHardyStep a b t = b - a := by
  unfold oneSidedHardyStep
  have e1 : (b + t) - (a + t) = (b + t) + -(a + t) := Int.sub_eq_add_neg
  have e2 : b - a = b + -a := Int.sub_eq_add_neg
  rw [e1, e2, Int.neg_add, Int.add_assoc b t (-a + -t),
    Int.add_left_comm t (-a) (-t), Int.add_right_neg t, Int.add_zero]

theorem symmetric_ap_factor_comm (s1 s2 : Int) :
    s1 * s2 = s2 * s1 := Int.mul_comm s1 s2

def diniSmoothSlack (ck hAlpha rhs : Int) : Int := rhs - ck * hAlpha

theorem dini_smooth_pos_when_slack (ck hAlpha rhs : Int) (h : ck * hAlpha <= rhs) :
    0 <= diniSmoothSlack ck hAlpha rhs := Int.sub_nonneg.mpr h

theorem sparse_domination_linear_comb (c1 c2 m1 m2 : Int) (hm1 : 0 <= m1) (hm2 : 0 <= m2)
    (hc1 : 0 <= c1) (hc2 : 0 <= c2) :
    0 <= c1 * m1 + c2 * m2 :=
  Int.add_nonneg (Int.mul_nonneg hc1 hm1) (Int.mul_nonneg hc2 hm2)

theorem carleson_zero_measure_vanishes (cMu mu : Int) :
    carlesonSlack cMu mu 0 = cMu * mu := by
  unfold carlesonSlack
  exact Int.sub_zero (cMu * mu)

theorem concrete_a2_three_weights :
    (1 + 4 + 9) * (36 + 9 + 4) = 686 := by
  decide

end OneSidedApCalderonZygmund
