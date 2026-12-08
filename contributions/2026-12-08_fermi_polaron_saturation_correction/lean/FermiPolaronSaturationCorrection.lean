/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11477
  Krom et al. — Fermi Polaron Spectroscopy Saturation Correction Bounds
  (20 theorems, Init-only).
-/

namespace FermiPolaronSaturationCorrection

def satDen1 (c0 a : Int) : Int := c0 - a

def satCorNum1 (c0 a : Int) : Int := c0 * a

def satDen2 (c0 a : Int) : Int := c0 * c0 - a * a

theorem satDen1_pos {c0 a : Int} (h : a < c0) : 0 < satDen1 c0 a :=
  Int.sub_pos_of_lt h

theorem satDen1_le_c0 {c0 a : Int} (ha : 0 <= a) : satDen1 c0 a <= c0 := by
  unfold satDen1
  rw [@Int.sub_eq_add_neg c0 a]
  have h := Int.add_le_add_left (Int.neg_nonpos_of_nonneg ha) c0
  rw [Int.add_zero] at h
  exact h

theorem satDen1_anti_a {c0 a1 a2 : Int} (h : a1 <= a2) : satDen1 c0 a2 <= satDen1 c0 a1 :=
  Int.sub_le_sub_left h c0

theorem satDen1_zero_a (c0 : Int) : satDen1 c0 0 = c0 := Int.sub_zero c0

theorem satCor1_ge_a_cleared {c0 a : Int} (hc : 0 <= c0) (ha : 0 <= a) (hac : a <= c0) :
    a * satDen1 c0 a <= satCorNum1 c0 a := by
  unfold satCorNum1
  rw [Int.mul_comm c0 a]
  have _ := hc
  exact Int.mul_le_mul_of_nonneg_left (satDen1_le_c0 ha) (Int.le_trans ha hac |> fun _ => ha)

theorem satCorNum1_nonneg {c0 a : Int} (hc : 0 <= c0) (ha : 0 <= a) : 0 <= satCorNum1 c0 a :=
  Int.mul_nonneg hc ha

theorem satCorNum1_zero_a (c0 : Int) : satCorNum1 c0 0 = 0 := Int.mul_zero c0

theorem satCorNum1_mono_a {c0 a1 a2 : Int} (hc : 0 <= c0) (h : a1 <= a2) :
    satCorNum1 c0 a1 <= satCorNum1 c0 a2 :=
  Int.mul_le_mul_of_nonneg_left h hc

theorem satDen2_factor (c0 a : Int) :
    satDen2 c0 a = (c0 - a) * (c0 + a) := by
  unfold satDen2
  rw [Int.sub_mul c0 a (c0 + a), @Int.mul_add c0 c0 a, @Int.mul_add a c0 a]
  rw [Int.mul_comm a c0, @Int.sub_eq_add_neg (c0 * c0 + c0 * a) (c0 * a + a * a)]
  rw [@Int.neg_add (c0 * a) (a * a), Int.add_assoc (c0 * c0) (c0 * a) (-(c0 * a) + -(a * a))]
  rw [<- Int.add_assoc (c0 * a) (-(c0 * a)) (-(a * a)), Int.add_right_neg, Int.zero_add]
  exact (@Int.sub_eq_add_neg (c0 * c0) (a * a)).symm

theorem satDen2_pos {c0 a : Int} (ha : 0 <= a) (hac : a < c0) :
    0 < satDen2 c0 a := by
  rw [satDen2_factor]
  have hc0 : 0 < c0 := Int.lt_of_le_of_lt ha hac
  exact Int.mul_pos (Int.sub_pos_of_lt hac) (Int.add_pos_of_pos_of_nonneg hc0 ha)

theorem satDen2_le_sq {c0 a : Int} : satDen2 c0 a <= c0 * c0 := by
  unfold satDen2
  have ha : 0 <= a * a := by
    cases (inferInstance : Decidable (0 <= a)) with
    | isTrue h => exact Int.mul_nonneg h h
    | isFalse hn =>
      have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
      have hm := Int.mul_nonneg hneg hneg
      rw [Int.neg_mul_neg] at hm
      exact hm
  rw [@Int.sub_eq_add_neg (c0 * c0) (a * a)]
  have h := Int.add_le_add_left (Int.neg_nonpos_of_nonneg ha) (c0 * c0)
  rw [Int.add_zero] at h
  exact h

theorem satDen2_zero_a (c0 : Int) : satDen2 c0 0 = c0 * c0 := by
  unfold satDen2
  rw [Int.mul_zero, Int.sub_zero]

theorem satDen2_anti_a {c0 a1 a2 : Int} (h1 : 0 <= a1) (h12 : a1 <= a2) :
    satDen2 c0 a2 <= satDen2 c0 a1 := by
  unfold satDen2
  have hs : a1 * a1 <= a2 * a2 :=
    Int.le_trans (Int.mul_le_mul_of_nonneg_left h12 h1) (Int.mul_le_mul_of_nonneg_right h12 (Int.le_trans h1 h12))
  exact Int.sub_le_sub_left hs (c0 * c0)

theorem satDen2_even_a (c0 a : Int) : satDen2 c0 (-a) = satDen2 c0 a := by
  unfold satDen2
  rw [Int.neg_mul_neg]

theorem satDen2_at_c0 (c0 : Int) : satDen2 c0 c0 = 0 := Int.sub_self (c0 * c0)

theorem satCor2_pythagorean : satDen2 5 3 = 16 := rfl

theorem satCor2_pythagorean_13 : satDen2 13 5 = 144 := rfl

theorem satDen1_sample : satDen1 10 3 = 7 := rfl

theorem satCorNum1_sample : satCorNum1 10 3 = 30 := rfl

theorem satDen2_sample : satDen2 10 4 = 84 := rfl

end FermiPolaronSaturationCorrection
