/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11304
  Chen et al. — FM-RAG Kish Effective Sample Bounds & Label Fusion
  (20 theorems, Init-only).
-/

namespace FmRagEffectiveSampleBounds

def kishGap2 (w1 w2 : Int) : Int := 2 * (w1 * w1 + w2 * w2) - (w1 + w2) * (w1 + w2)

def kishSlack2 (w1 w2 : Int) : Int := (w1 + w2) * (w1 + w2) - (w1 * w1 + w2 * w2)

def fuseLabel (scale al vTerm s : Int) : Int := al * vTerm + (scale - al) * s

theorem fm_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem kishGap2_eq_diff_sq (w1 w2 : Int) : kishGap2 w1 w2 = (w1 - w2) * (w1 - w2) := by
  unfold kishGap2
  have hp : (w1 + w2) * (w1 + w2) = (w1 * w1 + w2 * w2) + 2 * (w1 * w2) := by
    rw [Int.add_mul w1 w2 (w1 + w2), Int.mul_add w1 w1 w2, Int.mul_add w2 w1 w2, Int.mul_comm w2 w1]
    rw [Int.add_assoc (w1 * w1) (w1 * w2) (w1 * w2 + w2 * w2), <- Int.add_assoc (w1 * w2) (w1 * w2) (w2 * w2), <- Int.two_mul (w1 * w2)]
    rw [<- Int.add_assoc (w1 * w1) (2 * (w1 * w2)) (w2 * w2), Int.add_assoc (w1 * w1) (2 * (w1 * w2)) (w2 * w2)]
    rw [Int.add_comm (2 * (w1 * w2)) (w2 * w2), <- Int.add_assoc (w1 * w1) (w2 * w2) (2 * (w1 * w2))]
  have hm : (w1 - w2) * (w1 - w2) = (w1 * w1 + w2 * w2) + -(2 * (w1 * w2)) := by
    rw [Int.sub_mul w1 w2 (w1 - w2), Int.mul_sub w1 w1 w2, Int.mul_sub w2 w1 w2, Int.mul_comm w2 w1]
    rw [@Int.sub_eq_add_neg (w1 * w1 - w1 * w2) (w1 * w2 - w2 * w2), @Int.neg_sub (w1 * w2) (w2 * w2)]
    rw [@Int.sub_eq_add_neg (w1 * w1) (w1 * w2), @Int.sub_eq_add_neg (w2 * w2) (w1 * w2)]
    rw [Int.add_assoc (w1 * w1) (-(w1 * w2)) (w2 * w2 + -(w1 * w2))]
    rw [Int.add_comm (-(w1 * w2)) (w2 * w2 + -(w1 * w2)), Int.add_assoc (w2 * w2) (-(w1 * w2)) (-(w1 * w2))]
    rw [<- Int.add_assoc (w1 * w1) (w2 * w2) (-(w1 * w2) + -(w1 * w2))]
    rw [<- @Int.neg_add (w1 * w2) (w1 * w2), <- Int.two_mul (w1 * w2)]
  rw [hp, hm, Int.two_mul (w1 * w1 + w2 * w2)]
  rw [@Int.sub_eq_add_neg ((w1 * w1 + w2 * w2) + (w1 * w1 + w2 * w2)) ((w1 * w1 + w2 * w2) + 2 * (w1 * w2))]
  rw [@Int.neg_add (w1 * w1 + w2 * w2) (2 * (w1 * w2))]
  rw [Int.add_assoc (w1 * w1 + w2 * w2) (w1 * w1 + w2 * w2) (-(w1 * w1 + w2 * w2) + -(2 * (w1 * w2)))]
  rw [<- Int.add_assoc (w1 * w1 + w2 * w2) (-(w1 * w1 + w2 * w2)) (-(2 * (w1 * w2)))]
  rw [Int.add_right_neg, Int.zero_add]

theorem kishGap2_nonneg (w1 w2 : Int) : 0 <= kishGap2 w1 w2 := by
  rw [kishGap2_eq_diff_sq]
  exact fm_sq_nonneg (w1 - w2)

theorem kishGap2_uniform (w : Int) : kishGap2 w w = 0 := by
  rw [kishGap2_eq_diff_sq, Int.sub_self, Int.mul_zero]

theorem kishSlack2_eq_two_mul (w1 w2 : Int) : kishSlack2 w1 w2 = 2 * (w1 * w2) := by
  unfold kishSlack2
  have hp : (w1 + w2) * (w1 + w2) = (w1 * w1 + w2 * w2) + 2 * (w1 * w2) := by
    rw [Int.add_mul w1 w2 (w1 + w2), Int.mul_add w1 w1 w2, Int.mul_add w2 w1 w2, Int.mul_comm w2 w1]
    rw [Int.add_assoc (w1 * w1) (w1 * w2) (w1 * w2 + w2 * w2), <- Int.add_assoc (w1 * w2) (w1 * w2) (w2 * w2), <- Int.two_mul (w1 * w2)]
    rw [<- Int.add_assoc (w1 * w1) (2 * (w1 * w2)) (w2 * w2), Int.add_assoc (w1 * w1) (2 * (w1 * w2)) (w2 * w2)]
    rw [Int.add_comm (2 * (w1 * w2)) (w2 * w2), <- Int.add_assoc (w1 * w1) (w2 * w2) (2 * (w1 * w2))]
  rw [hp, Int.add_comm (w1 * w1 + w2 * w2) (2 * (w1 * w2)), Int.add_sub_cancel]

theorem kishSlack2_nonneg {w1 w2 : Int} (h1 : 0 <= w1) (h2 : 0 <= w2) :
    0 <= kishSlack2 w1 w2 := by
  rw [kishSlack2_eq_two_mul]
  exact Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 2)) (Int.mul_nonneg h1 h2)

theorem kishSlack2_singleton_right (w1 : Int) : kishSlack2 w1 0 = 0 := by
  rw [kishSlack2_eq_two_mul, Int.mul_zero, Int.mul_zero]

theorem fuseLabel_zero_alpha (scale vTerm s : Int) : fuseLabel scale 0 vTerm s = scale * s := by
  unfold fuseLabel
  rw [Int.zero_mul, Int.zero_add, Int.sub_zero]

theorem fuseLabel_full_alpha (scale vTerm s : Int) : fuseLabel scale scale vTerm s = scale * vTerm := by
  unfold fuseLabel
  rw [Int.sub_self, Int.zero_mul, Int.add_zero]

theorem fuseLabel_equal (scale al x : Int) : fuseLabel scale al x x = scale * x := by
  unfold fuseLabel
  rw [<- Int.add_mul al (scale - al) x]
  rw [@Int.sub_eq_add_neg scale al, Int.add_comm scale (-al), <- Int.add_assoc al (-al) scale, Int.add_right_neg, Int.zero_add]

theorem fuseLabel_nonneg {scale al vTerm s : Int}
    (ha : 0 <= al) (hs : al <= scale) (hv : 0 <= vTerm) (hss : 0 <= s) :
    0 <= fuseLabel scale al vTerm s :=
  Int.add_nonneg (Int.mul_nonneg ha hv) (Int.mul_nonneg (Int.sub_nonneg_of_le hs) hss)

theorem fuseLabel_le_scale {scale al vTerm s : Int}
    (ha : 0 <= al) (hs : al <= scale) (hv : vTerm <= 1) (hss : s <= 1) :
    fuseLabel scale al vTerm s <= scale := by
  unfold fuseLabel
  have h1 := Int.mul_le_mul_of_nonneg_left hv ha
  have h2 := Int.mul_le_mul_of_nonneg_left hss (Int.sub_nonneg_of_le hs)
  rw [Int.mul_one] at h1 h2
  have hs_sum := Int.add_le_add h1 h2
  have hrhs : al + (scale - al) = scale := by
    rw [@Int.sub_eq_add_neg scale al, Int.add_comm scale (-al), <- Int.add_assoc al (-al) scale, Int.add_right_neg, Int.zero_add]
  rw [hrhs] at hs_sum
  exact hs_sum

theorem fuseLabel_mono_v {scale al v1 v2 s : Int} (ha : 0 <= al) (hv : v1 <= v2) :
    fuseLabel scale al v1 s <= fuseLabel scale al v2 s :=
  Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hv ha) ((scale - al) * s)

theorem fuseLabel_mono_s {scale al vTerm s1 s2 : Int} (hs : al <= scale) (h : s1 <= s2) :
    fuseLabel scale al vTerm s1 <= fuseLabel scale al vTerm s2 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left h (Int.sub_nonneg_of_le hs)) (al * vTerm)

theorem kishGap2_symm (w1 w2 : Int) : kishGap2 w1 w2 = kishGap2 w2 w1 := by
  rw [kishGap2_eq_diff_sq, kishGap2_eq_diff_sq, <- Int.neg_sub w2 w1, Int.neg_mul_neg]

theorem kishSlack2_symm (w1 w2 : Int) : kishSlack2 w1 w2 = kishSlack2 w2 w1 := by
  rw [kishSlack2_eq_two_mul, kishSlack2_eq_two_mul, Int.mul_comm w1 w2]

theorem kishGap2_sample : kishGap2 1 3 = 4 := rfl

theorem kishSlack2_sample : kishSlack2 2 3 = 12 := rfl

theorem fuseLabel_sample : fuseLabel 4 1 3 5 = 18 := rfl

theorem fuseLabel_equal_sample : fuseLabel 4 1 7 7 = 28 := rfl

end FmRagEffectiveSampleBounds
