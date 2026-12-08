/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11347
  Su et al. — Fluid Antenna Steering Unit Norm & Aperture Bounds
  (20 theorems, Init-only).
-/

namespace FluidAntennaOceanSteerNorm

def steerNormSq (cXi sXi cPsi sPsi : Int) : Int :=
  (cXi * cPsi) * (cXi * cPsi) + (cXi * sPsi) * (cXi * sPsi) + sXi * sXi

def factorNormSq (cXi sXi cPsi sPsi : Int) : Int :=
  (cXi * cXi) * (cPsi * cPsi + sPsi * sPsi) + sXi * sXi

def antSpan (uLo uHi : Int) : Int := uHi - uLo

theorem fao_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem steerNormSq_eq_factor (cXi sXi cPsi sPsi : Int) :
    steerNormSq cXi sXi cPsi sPsi = factorNormSq cXi sXi cPsi sPsi := by
  unfold steerNormSq factorNormSq
  have h1 : (cXi * cPsi) * (cXi * cPsi) = (cXi * cXi) * (cPsi * cPsi) := by
    rw [Int.mul_assoc cXi cPsi (cXi * cPsi), <- Int.mul_assoc cPsi cXi cPsi, Int.mul_comm cPsi cXi]
    rw [Int.mul_assoc cXi cPsi cPsi, <- Int.mul_assoc cXi cXi (cPsi * cPsi)]
  have h2 : (cXi * sPsi) * (cXi * sPsi) = (cXi * cXi) * (sPsi * sPsi) := by
    rw [Int.mul_assoc cXi sPsi (cXi * sPsi), <- Int.mul_assoc sPsi cXi sPsi, Int.mul_comm sPsi cXi]
    rw [Int.mul_assoc cXi sPsi sPsi, <- Int.mul_assoc cXi cXi (sPsi * sPsi)]
  rw [h1, h2, <- Int.mul_add (cXi * cXi) (cPsi * cPsi) (sPsi * sPsi)]

theorem factorNormSq_unit {cXi sXi cPsi sPsi s2 : Int}
    (hPsi : cPsi * cPsi + sPsi * sPsi = s2) (hXi : (cXi * cXi) * s2 + sXi * sXi = s2) :
    factorNormSq cXi sXi cPsi sPsi = s2 := by
  unfold factorNormSq
  rw [hPsi, hXi]

theorem steerNormSq_nonneg (cXi sXi cPsi sPsi : Int) : 0 <= steerNormSq cXi sXi cPsi sPsi :=
  Int.add_nonneg (Int.add_nonneg (fao_sq_nonneg _) (fao_sq_nonneg _)) (fao_sq_nonneg _)

theorem steerNormSq_even_xi (cXi sXi cPsi sPsi : Int) :
    steerNormSq (-cXi) (-sXi) cPsi sPsi = steerNormSq cXi sXi cPsi sPsi := by
  unfold steerNormSq
  rw [Int.neg_mul cXi cPsi, Int.neg_mul cXi sPsi]
  rw [Int.neg_mul_neg (cXi * cPsi), Int.neg_mul_neg (cXi * sPsi), Int.neg_mul_neg sXi]

theorem steerNormSq_even_psi (cXi sXi cPsi sPsi : Int) :
    steerNormSq cXi sXi (-cPsi) (-sPsi) = steerNormSq cXi sXi cPsi sPsi := by
  unfold steerNormSq
  rw [Int.mul_neg cXi cPsi, Int.mul_neg cXi sPsi]
  rw [Int.neg_mul_neg (cXi * cPsi), Int.neg_mul_neg (cXi * sPsi)]

theorem steerNormSq_zenith (sXi cPsi sPsi : Int) :
    steerNormSq 0 sXi cPsi sPsi = sXi * sXi := by
  unfold steerNormSq
  rw [Int.zero_mul cPsi, Int.zero_mul 0, Int.zero_mul sPsi, Int.zero_mul 0, Int.add_zero, Int.zero_add]

theorem steerNormSq_horizon (cXi cPsi sPsi : Int) :
    steerNormSq cXi 0 cPsi sPsi = (cXi * cPsi) * (cXi * cPsi) + (cXi * sPsi) * (cXi * sPsi) := by
  unfold steerNormSq
  rw [Int.mul_zero, Int.add_zero]

theorem steerNormSq_ge_elev (cXi sXi cPsi sPsi : Int) :
    sXi * sXi <= steerNormSq cXi sXi cPsi sPsi := by
  unfold steerNormSq
  have h := Int.add_le_add_right
    (Int.add_nonneg (fao_sq_nonneg (cXi * cPsi)) (fao_sq_nonneg (cXi * sPsi)))
    (sXi * sXi)
  rw [Int.zero_add] at h
  exact h

theorem antSpan_nonneg {uLo uHi : Int} (h : uLo <= uHi) : 0 <= antSpan uLo uHi :=
  Int.sub_nonneg_of_le h

theorem antSpan_point (u : Int) : antSpan u u = 0 := Int.sub_self u

theorem antSpan_shift (uLo uHi s : Int) : antSpan (uLo + s) (uHi + s) = antSpan uLo uHi :=
  Int.add_sub_add_right uHi s uLo

theorem antSpan_mono_hi {uLo a b : Int} (h : a <= b) : antSpan uLo a <= antSpan uLo b :=
  Int.sub_le_sub_right h uLo

theorem antSpan_anti_lo {a b uHi : Int} (h : a <= b) : antSpan b uHi <= antSpan a uHi :=
  Int.sub_le_sub_left h uHi

theorem antSpan_sub_within {uLo u1 u2 uHi : Int} (h1 : uLo <= u1) (h2 : u2 <= uHi) :
    antSpan u1 u2 <= antSpan uLo uHi :=
  Int.sub_le_sub h2 h1

theorem antSpan_partition (a b c : Int) : antSpan a b + antSpan b c = antSpan a c := by
  unfold antSpan
  rw [Int.add_comm (b - a) (c - b)]
  rw [@Int.sub_eq_add_neg c b, @Int.sub_eq_add_neg b a, @Int.sub_eq_add_neg c a]
  rw [Int.add_assoc c (-b) (b + -a), <- Int.add_assoc (-b) b (-a), Int.add_left_neg, Int.zero_add]

theorem steerNormSq_sample : steerNormSq 5 0 3 4 = 625 := rfl

theorem factorNormSq_sample : factorNormSq 5 0 3 4 = 625 := rfl

theorem antSpan_sample : antSpan 2 9 = 7 := rfl

theorem steerNormSq_unit_sample : steerNormSq 1 0 1 0 = 1 := rfl

end FluidAntennaOceanSteerNorm
