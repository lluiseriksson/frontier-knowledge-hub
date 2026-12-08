/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11187
  Zheng & Xu — AI Weather Model ERA5 Studentized Variance Inflation
  (20 theorems, Init-only).
-/

namespace WeatherModelVarianceInflation

def varInflNum (nEff syy n y0 yBar : Int) : Int :=
  nEff * syy + syy + n * ((y0 - yBar) * (y0 - yBar))

def baseInflNum (nEff syy : Int) : Int := nEff * syy + syy

theorem wth_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem baseInflNum_factored (nEff syy : Int) : baseInflNum nEff syy = (nEff + 1) * syy := by
  unfold baseInflNum
  rw [Int.add_mul nEff 1 syy, Int.one_mul]

theorem varInflNum_ge_base {nEff syy n y0 yBar : Int} (hn : 0 <= n) :
    baseInflNum nEff syy <= varInflNum nEff syy n y0 yBar := by
  unfold varInflNum baseInflNum
  have hd : 0 <= n * ((y0 - yBar) * (y0 - yBar)) := Int.mul_nonneg hn (wth_sq_nonneg (y0 - yBar))
  have h1 := Int.add_le_add_left hd (nEff * syy + syy)
  rw [Int.add_zero] at h1
  exact h1

theorem varInflNum_nonneg {nEff syy n y0 yBar : Int}
    (hne : 0 <= nEff) (hs : 0 <= syy) (hn : 0 <= n) :
    0 <= varInflNum nEff syy n y0 yBar := by
  have hb : 0 <= baseInflNum nEff syy := Int.add_nonneg (Int.mul_nonneg hne hs) hs
  exact Int.le_trans hb (varInflNum_ge_base hn)

theorem varInflNum_pos {nEff syy n y0 yBar : Int}
    (hne : 0 <= nEff) (hs : 0 < syy) (hn : 0 <= n) :
    0 < varInflNum nEff syy n y0 yBar := by
  have hne2 : 0 <= nEff * syy := Int.mul_nonneg hne (Int.le_of_lt hs)
  have hb : 0 < baseInflNum nEff syy := by
    unfold baseInflNum
    exact Int.add_pos_of_nonneg_of_pos hne2 hs
  exact Int.lt_of_lt_of_le hb (varInflNum_ge_base hn)

theorem varInflNum_at_mean (nEff syy n yBar : Int) :
    varInflNum nEff syy n yBar yBar = baseInflNum nEff syy := by
  unfold varInflNum baseInflNum
  rw [Int.sub_self, Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem varInflNum_min_at_mean {nEff syy n y0 yBar : Int} (hn : 0 <= n) :
    varInflNum nEff syy n yBar yBar <= varInflNum nEff syy n y0 yBar := by
  rw [varInflNum_at_mean]
  exact varInflNum_ge_base hn

theorem varInflNum_shift (nEff syy n y0 yBar c : Int) :
    varInflNum nEff syy n (y0 + c) (yBar + c) = varInflNum nEff syy n y0 yBar := by
  unfold varInflNum
  rw [Int.add_sub_add_right]

theorem varInflNum_reflect (nEff syy n y0 yBar : Int) :
    varInflNum nEff syy n (2 * yBar - y0) yBar = varInflNum nEff syy n y0 yBar := by
  unfold varInflNum
  have hd : 2 * yBar - y0 - yBar = -(y0 - yBar) := by
    rw [Int.two_mul yBar, @Int.sub_eq_add_neg (yBar + yBar) y0, @Int.sub_eq_add_neg (yBar + yBar + -y0) yBar]
    rw [Int.add_comm (yBar + yBar) (-y0), Int.add_assoc (-y0) (yBar + yBar) (-yBar)]
    rw [Int.add_assoc yBar yBar (-yBar), Int.add_right_neg, Int.add_zero]
    rw [Int.add_comm (-y0) yBar, <- @Int.sub_eq_add_neg yBar y0, Int.neg_sub y0 yBar]
  rw [hd, Int.neg_mul_neg]

theorem varInflNum_swap_y (nEff syy n y0 yBar : Int) :
    varInflNum nEff syy n yBar y0 = varInflNum nEff syy n y0 yBar := by
  unfold varInflNum
  rw [<- Int.neg_sub y0 yBar, Int.neg_mul_neg]

theorem varInflNum_mono_n {nEff syy n1 n2 y0 yBar : Int} (hn : n1 <= n2) :
    varInflNum nEff syy n1 y0 yBar <= varInflNum nEff syy n2 y0 yBar := by
  unfold varInflNum
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hn (wth_sq_nonneg (y0 - yBar))) (nEff * syy + syy)

theorem varInflNum_mono_syy {nEff s1 s2 n y0 yBar : Int} (hne : 0 <= nEff) (hs : s1 <= s2) :
    varInflNum nEff s1 n y0 yBar <= varInflNum nEff s2 n y0 yBar := by
  unfold varInflNum
  exact Int.add_le_add_right (Int.add_le_add (Int.mul_le_mul_of_nonneg_left hs hne) hs) (n * ((y0 - yBar) * (y0 - yBar)))

theorem varInflNum_mono_nEff {ne1 ne2 syy n y0 yBar : Int} (hs : 0 <= syy) (hne : ne1 <= ne2) :
    varInflNum ne1 syy n y0 yBar <= varInflNum ne2 syy n y0 yBar := by
  unfold varInflNum
  exact Int.add_le_add_right (Int.add_le_add_right (Int.mul_le_mul_of_nonneg_right hne hs) syy) (n * ((y0 - yBar) * (y0 - yBar)))

theorem varInflNum_mono_dev {nEff syy n d1 d2 : Int} (hn : 0 <= n) (hd0 : 0 <= d1) (hd : d1 <= d2) :
    varInflNum nEff syy n d1 0 <= varInflNum nEff syy n d2 0 := by
  unfold varInflNum
  rw [Int.sub_zero, Int.sub_zero]
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left (Int.mul_le_mul hd hd hd0 (Int.le_trans hd0 hd)) hn) (nEff * syy + syy)

theorem varInflNum_zero_n (nEff syy y0 yBar : Int) :
    varInflNum nEff syy 0 y0 yBar = baseInflNum nEff syy := by
  unfold varInflNum baseInflNum
  rw [Int.zero_mul, Int.add_zero]

theorem varInflNum_slack (nEff syy n y0 yBar : Int) :
    varInflNum nEff syy n y0 yBar - baseInflNum nEff syy = n * ((y0 - yBar) * (y0 - yBar)) := by
  unfold varInflNum baseInflNum
  rw [Int.add_comm (nEff * syy + syy) (n * ((y0 - yBar) * (y0 - yBar))), Int.add_sub_cancel]

theorem varInflNum_sample : varInflNum 10 8 20 7 5 = 168 := rfl

theorem baseInflNum_sample : baseInflNum 10 8 = 88 := rfl

theorem varInflNum_center_sample : varInflNum 5 3 10 4 4 = 18 := rfl

theorem baseInflNum_factored_sample : (5 + 1) * 3 = 18 := rfl

end WeatherModelVarianceInflation
