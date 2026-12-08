/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11452
  Mennenga, Kunz & Shnir — Electroweak Sphaleron Yang-Mills & Higgs Structure
  (20 theorems, Init-only).
-/

namespace SphaleronElectroweakYangMillsCurvature

def ymField (dmuWn dnuWm g epsW : Int) : Int := dmuWn - dnuWm + g * epsW

def higgsPot (lam phi2 v2 : Int) : Int := lam * ((phi2 - v2) * (phi2 - v2))

def su2CrossComp (b1 c2 b2 c1 : Int) : Int := b1 * c2 - b2 * c1

theorem sphal_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem su2CrossComp_diag (b1 b2 : Int) : su2CrossComp b1 b2 b2 b1 = 0 := by
  unfold su2CrossComp
  rw [Int.mul_comm b2 b1, Int.sub_self]

theorem su2CrossComp_antisymm (b1 c2 b2 c1 : Int) :
    su2CrossComp b1 c2 b2 c1 = -(su2CrossComp c1 b2 c2 b1) := by
  unfold su2CrossComp
  rw [Int.neg_sub (c1 * b2) (c2 * b1), Int.mul_comm c2 b1, Int.mul_comm c1 b2]

theorem ymField_diag_zero (d g : Int) : ymField d d g 0 = 0 := by
  unfold ymField
  rw [Int.sub_self, Int.mul_zero, Int.add_zero]

theorem ymField_abelian_limit (dmuWn dnuWm epsW : Int) :
    ymField dmuWn dnuWm 0 epsW = dmuWn - dnuWm := by
  unfold ymField
  rw [Int.zero_mul, Int.add_zero]

theorem ymField_abelian_antisymm (a b : Int) :
    ymField a b 0 0 = -(ymField b a 0 0) := by
  rw [ymField_abelian_limit, ymField_abelian_limit, Int.neg_sub]

theorem ymField_antisymm (a b g e : Int) :
    ymField a b g e = -(ymField b a g (-e)) := by
  unfold ymField
  rw [Int.mul_neg g e, @Int.neg_add (b - a) (-(g * e)), Int.neg_sub b a, Int.neg_neg]

theorem ymField_commuting_bg (dmuWn dnuWm g : Int) :
    ymField dmuWn dnuWm g 0 = dmuWn - dnuWm := by
  unfold ymField
  rw [Int.mul_zero, Int.add_zero]

theorem ymField_mono_eps {a b g e1 e2 : Int} (hg : 0 <= g) (he : e1 <= e2) :
    ymField a b g e1 <= ymField a b g e2 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left he hg) (a - b)

theorem ymField_mono_dmu {a1 a2 b g e : Int} (ha : a1 <= a2) :
    ymField a1 b g e <= ymField a2 b g e :=
  Int.add_le_add_right (Int.sub_le_sub_right ha b) (g * e)

theorem higgsPot_nonneg {lam : Int} (hl : 0 <= lam) (phi2 v2 : Int) :
    0 <= higgsPot lam phi2 v2 :=
  Int.mul_nonneg hl (sphal_sq_nonneg (phi2 - v2))

theorem higgsPot_vacuum (lam v2 : Int) : higgsPot lam v2 v2 = 0 := by
  unfold higgsPot
  rw [Int.sub_self, Int.mul_zero, Int.mul_zero]

theorem higgsPot_zero_lam (phi2 v2 : Int) : higgsPot 0 phi2 v2 = 0 :=
  Int.zero_mul _

theorem higgsPot_even (lam phi2 v2 : Int) : higgsPot lam phi2 v2 = higgsPot lam v2 phi2 := by
  unfold higgsPot
  have h : (phi2 - v2) * (phi2 - v2) = (v2 - phi2) * (v2 - phi2) := by
    rw [<- Int.neg_sub v2 phi2, Int.neg_mul_neg]
  rw [h]

theorem higgsPot_mono_lam {l1 l2 : Int} (hl : l1 <= l2) (phi2 v2 : Int) :
    higgsPot l1 phi2 v2 <= higgsPot l2 phi2 v2 :=
  Int.mul_le_mul_of_nonneg_right hl (sphal_sq_nonneg (phi2 - v2))

theorem higgsPot_eq_zero_of_pos_lam {lam phi2 v2 : Int}
    (hl : 0 < lam) (hz : higgsPot lam phi2 v2 = 0) : phi2 = v2 := by
  unfold higgsPot at hz
  cases Int.mul_eq_zero.mp hz with
  | inl hlz => exact absurd hlz (Int.ne_of_gt hl)
  | inr hsq =>
    cases Int.mul_eq_zero.mp hsq with
    | inl h1 => exact Int.sub_eq_zero.mp h1
    | inr h2 => exact Int.sub_eq_zero.mp h2

theorem ymField_scale_gauge (g1 g2 e : Int) :
    ymField 0 0 (g1 + g2) e = ymField 0 0 g1 e + ymField 0 0 g2 e := by
  unfold ymField
  rw [Int.sub_self, Int.zero_add, Int.zero_add, Int.zero_add, Int.add_mul]

theorem su2CrossComp_sample : su2CrossComp 2 5 3 4 = -2 := rfl

theorem ymField_sample : ymField 7 2 3 4 = 17 := rfl

theorem higgsPot_sample : higgsPot 3 5 2 = 27 := rfl

end SphaleronElectroweakYangMillsCurvature
