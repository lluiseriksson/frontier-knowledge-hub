/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11294
  Pati, Rana & Vicini — Electroweak Quark Z-Vertex Couplings & Mixing Angle
  (20 theorems, Init-only).
-/

namespace QuarkWeakMixingAngleVertex

def gvScaled (t3 ef sw2 : Int) : Int := t3 - ef * sw2

def gaScaled (t3 : Int) : Int := t3

def sEffNum (t3 gv ga : Int) : Int := t3 * (ga - gv)

theorem tree_cancel_num (t3 ef sw2 : Int) :
    gaScaled t3 - gvScaled t3 ef sw2 = ef * sw2 := by
  unfold gaScaled gvScaled
  rw [@Int.sub_eq_add_neg t3 (t3 - ef * sw2), @Int.neg_sub t3 (ef * sw2)]
  rw [@Int.sub_eq_add_neg (ef * sw2) t3, Int.add_comm (ef * sw2) (-t3)]
  rw [<- Int.add_assoc t3 (-t3) (ef * sw2), Int.add_right_neg, Int.zero_add]

theorem sEffNum_tree_identity (t3 ef sw2 : Int) :
    sEffNum t3 (gvScaled t3 ef sw2) (gaScaled t3) = t3 * (ef * sw2) := by
  unfold sEffNum
  rw [tree_cancel_num]

theorem gvScaled_neutral (t3 sw2 : Int) : gvScaled t3 0 sw2 = t3 := by
  unfold gvScaled
  rw [Int.zero_mul, Int.sub_zero]

theorem gvScaled_zero_mix (t3 ef : Int) : gvScaled t3 ef 0 = t3 := by
  unfold gvScaled
  rw [Int.mul_zero, Int.sub_zero]

theorem gvScaled_anti_sw2 {t3 ef s1 s2 : Int} (he : 0 <= ef) (hs : s1 <= s2) :
    gvScaled t3 ef s2 <= gvScaled t3 ef s1 :=
  Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_left hs he) t3

theorem gvScaled_mono_t3 {a b ef sw2 : Int} (h : a <= b) :
    gvScaled a ef sw2 <= gvScaled b ef sw2 := Int.sub_le_sub_right h (ef * sw2)

theorem gvScaled_up_quarks_diff (sw2 : Int) :
    gvScaled 3 4 sw2 - gvScaled (-3) (-2) sw2 = 6 - 6 * sw2 := by
  unfold gvScaled
  rw [Int.neg_mul 2 sw2, @Int.sub_eq_add_neg (-3) (-(2 * sw2)), Int.neg_neg]
  rw [@Int.sub_eq_add_neg (3 - 4 * sw2) (-3 + 2 * sw2), @Int.neg_add (-3) (2 * sw2), Int.neg_neg]
  rw [@Int.sub_eq_add_neg 3 (4 * sw2), Int.add_assoc 3 (-(4 * sw2)) (3 + -(2 * sw2))]
  rw [Int.add_comm (-(4 * sw2)) (3 + -(2 * sw2)), Int.add_assoc 3 (-(2 * sw2)) (-(4 * sw2))]
  rw [<- Int.add_assoc 3 3 (-(2 * sw2) + -(4 * sw2))]
  have h6 : (3 : Int) + 3 = 6 := rfl
  have h24 : (2 : Int) + 4 = 6 := rfl
  rw [h6, <- @Int.neg_add (2 * sw2) (4 * sw2), <- Int.add_mul 2 4 sw2, h24, Int.sub_eq_add_neg]

theorem sEffNum_pure_axial (t3 ga : Int) : sEffNum t3 ga ga = 0 := by
  unfold sEffNum
  rw [Int.sub_self, Int.mul_zero]

theorem sEffNum_pure_vector_zero (t3 ga : Int) : sEffNum t3 0 ga = t3 * ga := by
  unfold sEffNum
  rw [Int.sub_zero]

theorem sEffNum_nonneg {t3 gv ga : Int} (ht : 0 <= t3) (hg : gv <= ga) :
    0 <= sEffNum t3 gv ga :=
  Int.mul_nonneg ht (Int.sub_nonneg_of_le hg)

theorem sEffNum_anti_gv {t3 g1 g2 ga : Int} (ht : 0 <= t3) (hg : g1 <= g2) :
    sEffNum t3 g2 ga <= sEffNum t3 g1 ga :=
  Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_left hg ga) ht

theorem sEffNum_mono_ga {t3 gv a1 a2 : Int} (ht : 0 <= t3) (ha : a1 <= a2) :
    sEffNum t3 gv a1 <= sEffNum t3 gv a2 :=
  Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_right ha gv) ht

theorem up_down_charge_gap : (2 : Int) - (-1) = 3 := rfl

theorem quark_isospin_sum : (1 : Int) + (-1) = 0 := rfl

theorem up_quark_iso3_pos : (0 : Int) < 1 := by decide

theorem down_quark_iso3_neg : (-1 : Int) < 0 := by decide

theorem gvScaled_up_sample : gvScaled 3 4 1 = -1 := rfl

theorem gvScaled_down_sample : gvScaled (-3) (-2) 1 = -1 := rfl

theorem sEffNum_sample : sEffNum 3 (-1) 3 = 12 := rfl

theorem tree_cancel_sample : gaScaled 3 - gvScaled 3 4 2 = 8 := rfl

end QuarkWeakMixingAngleVertex
