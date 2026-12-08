/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11342
  Han, Zhan & Gentine — Rubisco Assimilation & Stomatal Scaling Bounds
  (20 theorems, Init-only).
-/

namespace EcophysiologyRubiscoStomatalBounds

def grossNum (vc ci gs : Int) : Int := vc * (ci - gs)

def vcEco (lai vcLeaf : Int) : Int := lai * vcLeaf

def medlynExcess (k an : Int) : Int := k * an

theorem grossNum_comp_point (vc gs : Int) : grossNum vc gs gs = 0 := by
  unfold grossNum
  rw [Int.sub_self, Int.mul_zero]

theorem grossNum_zero_vc (ci gs : Int) : grossNum 0 ci gs = 0 := Int.zero_mul _

theorem grossNum_nonneg {vc ci gs : Int} (hv : 0 <= vc) (hc : gs <= ci) :
    0 <= grossNum vc ci gs :=
  Int.mul_nonneg hv (Int.sub_nonneg_of_le hc)

theorem grossNum_pos {vc ci gs : Int} (hv : 0 < vc) (hc : gs < ci) :
    0 < grossNum vc ci gs :=
  Int.mul_pos hv (Int.sub_pos_of_lt hc)

theorem grossNum_mono_ci {vc c1 c2 gs : Int} (hv : 0 <= vc) (hc : c1 <= c2) :
    grossNum vc c1 gs <= grossNum vc c2 gs :=
  Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_right hc gs) hv

theorem grossNum_anti_gs {vc ci g1 g2 : Int} (hv : 0 <= vc) (hg : g1 <= g2) :
    grossNum vc ci g2 <= grossNum vc ci g1 :=
  Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_left hg ci) hv

theorem grossNum_mono_vc {v1 v2 ci gs : Int} (hv : v1 <= v2) (hc : gs <= ci) :
    grossNum v1 ci gs <= grossNum v2 ci gs :=
  Int.mul_le_mul_of_nonneg_right hv (Int.sub_nonneg_of_le hc)

theorem grossNum_lt_cap {vc ci gs kc : Int}
    (hv : 0 < vc) (hgs : 0 < gs) (hkc : 0 <= kc) :
    grossNum vc ci gs < vc * (ci + kc) := by
  unfold grossNum
  have h1 : ci - gs < ci := by
    rw [@Int.sub_eq_add_neg ci gs]
    have hneg : -gs < 0 := by
      have h0 := Int.neg_lt_neg hgs
      rw [Int.neg_zero] at h0
      exact h0
    have hlt := Int.add_lt_add_left hneg ci
    rw [Int.add_zero] at hlt
    exact hlt
  have h2 : ci <= ci + kc := by
    have h := Int.add_le_add_left hkc ci
    rw [Int.add_zero] at h
    exact h
  exact Int.mul_lt_mul_of_pos_left (Int.lt_of_lt_of_le h1 h2) hv

theorem vcEco_nonneg {lai vcLeaf : Int} (hl : 0 <= lai) (hv : 0 <= vcLeaf) :
    0 <= vcEco lai vcLeaf := Int.mul_nonneg hl hv

theorem vcEco_zero_lai (vcLeaf : Int) : vcEco 0 vcLeaf = 0 := Int.zero_mul vcLeaf

theorem vcEco_unit_lai (vcLeaf : Int) : vcEco 1 vcLeaf = vcLeaf := Int.one_mul vcLeaf

theorem vcEco_mono_lai {l1 l2 vc : Int} (hl : l1 <= l2) (hv : 0 <= vc) :
    vcEco l1 vc <= vcEco l2 vc := Int.mul_le_mul_of_nonneg_right hl hv

theorem vcEco_add_lai (l1 l2 vc : Int) :
    vcEco (l1 + l2) vc = vcEco l1 vc + vcEco l2 vc := Int.add_mul l1 l2 vc

theorem medlynExcess_nonneg {k an : Int} (hk : 0 <= k) (ha : 0 <= an) :
    0 <= medlynExcess k an := Int.mul_nonneg hk ha

theorem medlynExcess_zero_an (k : Int) : medlynExcess k 0 = 0 := Int.mul_zero k

theorem medlynExcess_mono_an {k a1 a2 : Int} (hk : 0 <= k) (ha : a1 <= a2) :
    medlynExcess k a1 <= medlynExcess k a2 := Int.mul_le_mul_of_nonneg_left ha hk

theorem grossNum_sample : grossNum 60 280 40 = 14400 := rfl

theorem grossNum_sample_zero : grossNum 80 40 40 = 0 := rfl

theorem vcEco_sample : vcEco 3 60 = 180 := rfl

theorem medlynExcess_sample : medlynExcess 8 15 = 120 := rfl

end EcophysiologyRubiscoStomatalBounds
