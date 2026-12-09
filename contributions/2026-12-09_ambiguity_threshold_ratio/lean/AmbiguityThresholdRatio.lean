/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10970
  Fujii & Hashidate — Ambiguity Aversion Treatment Threshold Ratio Bounds
  (20 theorems, Init-only).
-/

namespace AmbiguityThresholdRatio

def threshNum (uc vm : Int) : Int := uc - vm

def threshDen (vp vm : Int) : Int := vp - vm

def threshGap (vp uc : Int) : Int := vp - uc

theorem threshNum_pos {vm uc : Int} (h : vm < uc) : 0 < threshNum uc vm :=
  Int.sub_pos.mpr h

theorem threshNum_nonneg {vm uc : Int} (h : vm <= uc) : 0 <= threshNum uc vm :=
  Int.sub_nonneg_of_le h

theorem threshDen_pos {vm vp : Int} (h : vm < vp) : 0 < threshDen vp vm :=
  Int.sub_pos.mpr h

theorem threshNum_le_den {vm uc vp : Int} (h : uc <= vp) :
    threshNum uc vm <= threshDen vp vm :=
  Int.sub_le_sub_right h vm

theorem threshNum_plus_gap (vm uc vp : Int) :
    threshNum uc vm + threshGap vp uc = threshDen vp vm := by
  unfold threshNum threshGap threshDen
  rw [@Int.sub_eq_add_neg uc vm, @Int.sub_eq_add_neg vp uc, @Int.sub_eq_add_neg vp vm]
  rw [Int.add_comm (uc + -vm) (vp + -uc), Int.add_assoc vp (-uc) (uc + -vm)]
  rw [<- Int.add_assoc (-uc) uc (-vm), Int.add_left_neg, Int.zero_add]

theorem threshGap_nonneg {uc vp : Int} (h : uc <= vp) : 0 <= threshGap vp uc :=
  Int.sub_nonneg_of_le h

theorem threshGap_zero (vp : Int) : threshGap vp vp = 0 := Int.sub_self vp

theorem threshNum_eq_den_at_vp (vp vm : Int) : threshNum vp vm = threshDen vp vm := rfl

theorem threshNum_zero_at_vm (vm : Int) : threshNum vm vm = 0 := Int.sub_self vm

theorem thresh_shift_invariance_num (uc vm s : Int) :
    threshNum (uc + s) (vm + s) = threshNum uc vm := by
  unfold threshNum
  rw [@Int.sub_eq_add_neg (uc + s) (vm + s), @Int.neg_add vm s]
  rw [Int.add_assoc uc s (-vm + -s), Int.add_comm s (-vm + -s)]
  rw [Int.add_assoc (-vm) (-s) s, Int.add_left_neg, Int.add_zero]
  rw [<- @Int.sub_eq_add_neg uc vm]

theorem thresh_shift_invariance_den (vp vm s : Int) :
    threshDen (vp + s) (vm + s) = threshDen vp vm :=
  thresh_shift_invariance_num vp vm s

theorem thresh_scale_num (k uc vm : Int) :
    threshNum (k * uc) (k * vm) = k * threshNum uc vm :=
  (Int.mul_sub k uc vm).symm

theorem thresh_scale_den (k vp vm : Int) :
    threshDen (k * vp) (k * vm) = k * threshDen vp vm :=
  (Int.mul_sub k vp vm).symm

theorem threshNum_mono_uc {u1 u2 vm : Int} (h : u1 <= u2) :
    threshNum u1 vm <= threshNum u2 vm :=
  Int.sub_le_sub_right h vm

theorem threshNum_anti_vm {uc m1 m2 : Int} (h : m1 <= m2) :
    threshNum uc m2 <= threshNum uc m1 :=
  Int.sub_le_sub_left h uc

theorem threshDen_mono_vp {p1 p2 vm : Int} (h : p1 <= p2) :
    threshDen p1 vm <= threshDen p2 vm :=
  Int.sub_le_sub_right h vm

theorem threshDen_anti_vm {vp m1 m2 : Int} (h : m1 <= m2) :
    threshDen vp m2 <= threshDen vp m1 :=
  Int.sub_le_sub_left h vp

theorem thresh_strict_order {vm uc vp : Int} (h1 : vm < uc) (h2 : uc <= vp) :
    0 < threshDen vp vm :=
  threshDen_pos (Int.lt_of_lt_of_le h1 h2)

theorem thresh_cross_mono {uc1 uc2 vp vm : Int}
    (hden : 0 <= threshDen vp vm) (hu : uc1 <= uc2) :
    threshNum uc1 vm * threshDen vp vm <= threshNum uc2 vm * threshDen vp vm :=
  Int.mul_le_mul_of_nonneg_right (threshNum_mono_uc hu) hden

theorem thresh_midpoint (vm d : Int) :
    2 * threshNum (vm + d) vm = threshDen (vm + 2 * d) vm := by
  unfold threshNum threshDen
  rw [Int.add_comm vm d, Int.add_sub_cancel, Int.add_comm vm (2 * d), Int.add_sub_cancel]

end AmbiguityThresholdRatio
