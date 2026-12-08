/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11344
  Teixeira et al. — Gaussian Mixture Label Symmetry & Variance Excess
  (20 theorems, Init-only).
-/

namespace GaussianMixtureLabelSymmetry

def mixMeanS (scale p m1 m2 : Int) : Int := p * m1 + (scale - p) * m2

def mixVarExcess (scale p m1 m2 : Int) : Int := p * (scale - p) * ((m1 - m2) * (m1 - m2))

theorem gmm_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem mixMeanS_swap (scale p m1 m2 : Int) :
    mixMeanS scale (scale - p) m2 m1 = mixMeanS scale p m1 m2 := by
  unfold mixMeanS
  have hid : scale - (scale - p) = p := by
    rw [@Int.sub_eq_add_neg scale (scale - p), @Int.neg_sub scale p]
    rw [@Int.sub_eq_add_neg p scale, Int.add_comm p (-scale)]
    rw [<- Int.add_assoc scale (-scale) p, Int.add_right_neg, Int.zero_add]
  rw [hid, Int.add_comm ((scale - p) * m2) (p * m1)]

theorem mixVarExcess_swap (scale p m1 m2 : Int) :
    mixVarExcess scale (scale - p) m2 m1 = mixVarExcess scale p m1 m2 := by
  unfold mixVarExcess
  have hid : scale - (scale - p) = p := by
    rw [@Int.sub_eq_add_neg scale (scale - p), @Int.neg_sub scale p]
    rw [@Int.sub_eq_add_neg p scale, Int.add_comm p (-scale)]
    rw [<- Int.add_assoc scale (-scale) p, Int.add_right_neg, Int.zero_add]
  have hsq : (m2 - m1) * (m2 - m1) = (m1 - m2) * (m1 - m2) := by
    rw [<- Int.neg_sub m1 m2, Int.neg_mul_neg]
  rw [hid, Int.mul_comm (scale - p) p, hsq]

theorem mixVarExcess_nonneg {scale p : Int} (hp : 0 <= p) (hs : p <= scale) (m1 m2 : Int) :
    0 <= mixVarExcess scale p m1 m2 :=
  Int.mul_nonneg (Int.mul_nonneg hp (Int.sub_nonneg_of_le hs)) (gmm_sq_nonneg (m1 - m2))

theorem mixVarExcess_eq_means (scale p m : Int) : mixVarExcess scale p m m = 0 := by
  unfold mixVarExcess
  rw [Int.sub_self, Int.mul_zero, Int.mul_zero]

theorem mixVarExcess_p_zero (scale m1 m2 : Int) : mixVarExcess scale 0 m1 m2 = 0 := by
  unfold mixVarExcess
  rw [Int.zero_mul, Int.zero_mul]

theorem mixVarExcess_p_full (scale m1 m2 : Int) : mixVarExcess scale scale m1 m2 = 0 := by
  unfold mixVarExcess
  rw [Int.sub_self, Int.mul_zero, Int.zero_mul]

theorem mixMeanS_eq_means (scale p m : Int) : mixMeanS scale p m m = scale * m := by
  unfold mixMeanS
  rw [<- Int.add_mul p (scale - p) m]
  rw [@Int.sub_eq_add_neg scale p, Int.add_comm scale (-p), <- Int.add_assoc p (-p) scale, Int.add_right_neg, Int.zero_add]

theorem mixMeanS_p_zero (scale m1 m2 : Int) : mixMeanS scale 0 m1 m2 = scale * m2 := by
  unfold mixMeanS
  rw [Int.zero_mul, Int.zero_add, Int.sub_zero]

theorem mixMeanS_p_full (scale m1 m2 : Int) : mixMeanS scale scale m1 m2 = scale * m1 := by
  unfold mixMeanS
  rw [Int.sub_self, Int.zero_mul, Int.add_zero]

theorem mixMeanS_mono_m1 {scale p m1a m1b m2 : Int} (hp : 0 <= p) (hm : m1a <= m1b) :
    mixMeanS scale p m1a m2 <= mixMeanS scale p m1b m2 :=
  Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hm hp) ((scale - p) * m2)

theorem mixMeanS_mono_m2 {scale p m1 m2a m2b : Int} (hs : p <= scale) (hm : m2a <= m2b) :
    mixMeanS scale p m1 m2a <= mixMeanS scale p m1 m2b :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hm (Int.sub_nonneg_of_le hs)) (p * m1)

theorem mixMeanS_nonneg {scale p m1 m2 : Int}
    (hp : 0 <= p) (hs : p <= scale) (h1 : 0 <= m1) (h2 : 0 <= m2) :
    0 <= mixMeanS scale p m1 m2 :=
  Int.add_nonneg (Int.mul_nonneg hp h1) (Int.mul_nonneg (Int.sub_nonneg_of_le hs) h2)

theorem mixVarExcess_symm_means (scale p m1 m2 : Int) :
    mixVarExcess scale p m1 m2 = mixVarExcess scale p m2 m1 := by
  unfold mixVarExcess
  have hsq : (m1 - m2) * (m1 - m2) = (m2 - m1) * (m2 - m1) := by
    rw [<- Int.neg_sub m2 m1, Int.neg_mul_neg]
  rw [hsq]

theorem tau_involution (scale p : Int) : scale - (scale - p) = p := by
  rw [@Int.sub_eq_add_neg scale (scale - p), @Int.neg_sub scale p]
  rw [@Int.sub_eq_add_neg p scale, Int.add_comm p (-scale)]
  rw [<- Int.add_assoc scale (-scale) p, Int.add_right_neg, Int.zero_add]

theorem mixVarExcess_zero_scale_zero : mixVarExcess 0 0 3 7 = 0 := rfl

theorem mixMeanS_sample : mixMeanS 3 1 4 7 = 18 := rfl

theorem mixMeanS_swap_sample : mixMeanS 3 2 7 4 = 18 := rfl

theorem mixVarExcess_sample : mixVarExcess 3 1 2 5 = 18 := rfl

theorem tau_involution_sample : (5 : Int) - (5 - 2) = 2 := rfl

end GaussianMixtureLabelSymmetry
