/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11475
  Merabet et al. — Isopartner Electric & Dark Charge Quantization
  (20 theorems, Init-only).
-/

namespace IsopartnerHyperchargeQuantization

def qCharge (t3l t3h x : Int) : Int := t3l + t3h + x

def dCharge (t3h m : Int) : Int := t3h + m

def isoGap (t3l x m : Int) : Int := t3l + x - m

theorem qCharge_diff_dCharge (t3l t3h x m : Int) :
    qCharge t3l t3h x - dCharge t3h m = isoGap t3l x m := by
  unfold qCharge dCharge isoGap
  rw [@Int.sub_eq_add_neg (t3l + t3h + x) (t3h + m), @Int.neg_add t3h m]
  rw [Int.add_assoc t3l t3h x, Int.add_comm t3h x, <- Int.add_assoc t3l x t3h]
  rw [Int.add_assoc (t3l + x) t3h (-t3h + -m), <- Int.add_assoc t3h (-t3h) (-m), Int.add_right_neg, Int.zero_add]
  exact (@Int.sub_eq_add_neg (t3l + x) m).symm

theorem qCharge_neutral_shift (t3l t3h x : Int) :
    qCharge t3l t3h x - x = t3l + t3h :=
  Int.add_sub_cancel (t3l + t3h) x

theorem qCharge_flip (t3l t3h x : Int) :
    qCharge (-t3l) (-t3h) (-x) = -(qCharge t3l t3h x) := by
  unfold qCharge
  rw [@Int.neg_add (t3l + t3h) x, @Int.neg_add t3l t3h]

theorem qCharge_doublet_step (t3h x : Int) :
    qCharge 3 t3h x - qCharge (-3) t3h x = 6 := by
  unfold qCharge
  rw [Int.add_sub_add_right (3 + t3h) x (-3 + t3h)]
  rw [Int.add_sub_add_right (3 : Int) t3h (-3)]
  rfl

theorem qCharge_h_step (t3l x : Int) :
    qCharge t3l 3 x - qCharge t3l (-3) x = 6 := by
  unfold qCharge
  rw [Int.add_sub_add_right (t3l + 3) x (t3l + -3)]
  rw [Int.add_comm t3l 3, Int.add_comm t3l (-3), Int.add_sub_add_right (3 : Int) t3l (-3)]
  rfl

theorem dCharge_h_step (m : Int) : dCharge 3 m - dCharge (-3) m = 6 := by
  unfold dCharge
  rw [Int.add_sub_add_right (3 : Int) m (-3)]
  rfl

theorem dCharge_neutral_iff (t3h : Int) : dCharge t3h (-t3h) = 0 :=
  Int.add_right_neg t3h

theorem dCharge_comm (t3h m : Int) : dCharge t3h m = dCharge m t3h :=
  Int.add_comm t3h m

theorem qCharge_neutral_of_zero (t3l t3h : Int) :
    qCharge t3l t3h (-(t3l + t3h)) = 0 :=
  Int.add_right_neg (t3l + t3h)

theorem qCharge_mono_x {t3l t3h x1 x2 : Int} (h : x1 <= x2) :
    qCharge t3l t3h x1 <= qCharge t3l t3h x2 :=
  Int.add_le_add_left h (t3l + t3h)

theorem dCharge_mono_m {t3h m1 m2 : Int} (h : m1 <= m2) :
    dCharge t3h m1 <= dCharge t3h m2 :=
  Int.add_le_add_left h t3h

theorem isoGap_zero (t3l x : Int) : isoGap t3l x (t3l + x) = 0 := Int.sub_self _

theorem isoGap_shift (t3l x m c : Int) :
    isoGap t3l (x + c) (m + c) = isoGap t3l x m := by
  unfold isoGap
  rw [<- Int.add_assoc t3l x c]
  exact Int.add_sub_add_right (t3l + x) c m

theorem qCharge_sm_nu : qCharge 3 0 (-3) = 0 := rfl

theorem qCharge_sm_e : qCharge (-3) 0 (-3) = -6 := rfl

theorem qCharge_sm_u : qCharge 3 0 1 = 4 := rfl

theorem qCharge_sm_d : qCharge (-3) 0 1 = -2 := rfl

theorem qCharge_dm_neutral : qCharge 0 3 (-3) = 0 := rfl

theorem dCharge_dm_neutral : dCharge 3 (-3) = 0 := rfl

theorem isoGap_sample : isoGap 3 1 (-2) = 6 := rfl

end IsopartnerHyperchargeQuantization
