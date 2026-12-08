/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11362
  Prodius, Konar & Zakrzewski — Dicke Cavity Lindblad Trace & Mpemba Gap
  (20 theorems, Init-only).
-/

namespace MpembaSuperradiantLindbladDecay

def dissTrace3 (kap r11 r22 : Int) : Int :=
  kap * r11 + kap * (2 * r22 - r11) + (-(2 * kap * r22))

def mpembaGap (lam1 lam2 : Int) : Int := lam2 - lam1

def commDiag (h12 r21 : Int) : Int := h12 * r21 - r21 * h12

theorem dissTrace3_zero (kap r11 r22 : Int) : dissTrace3 kap r11 r22 = 0 := by
  unfold dissTrace3
  rw [<- Int.mul_add kap r11 (2 * r22 - r11)]
  rw [@Int.sub_eq_add_neg (2 * r22) r11, Int.add_comm (2 * r22) (-r11)]
  rw [<- Int.add_assoc r11 (-r11) (2 * r22), Int.add_right_neg, Int.zero_add]
  rw [<- Int.mul_assoc kap 2 r22, Int.mul_comm kap 2, Int.add_right_neg]

theorem commDiag_zero (h12 r21 : Int) : commDiag h12 r21 = 0 := by
  unfold commDiag
  rw [Int.mul_comm r21 h12, Int.sub_self]

theorem groundGain_nonneg {kap r11 : Int} (hk : 0 <= kap) (hr : 0 <= r11) :
    0 <= kap * r11 := Int.mul_nonneg hk hr

theorem topLoss_nonpos {kap r22 : Int} (hk : 0 <= kap) (hr : 0 <= r22) :
    -(2 * kap * r22) <= 0 :=
  Int.neg_nonpos_of_nonneg (Int.mul_nonneg (Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 2)) hk) hr)

theorem mpembaGap_pos {l1 l2 : Int} (h : l1 < l2) : 0 < mpembaGap l1 l2 :=
  Int.sub_pos_of_lt h

theorem mpembaGap_nonneg {l1 l2 : Int} (h : l1 <= l2) : 0 <= mpembaGap l1 l2 :=
  Int.sub_nonneg_of_le h

theorem mpembaGap_zero (l : Int) : mpembaGap l l = 0 := Int.sub_self l

theorem mpembaGap_shift (l1 l2 c : Int) : mpembaGap (l1 + c) (l2 + c) = mpembaGap l1 l2 := by
  unfold mpembaGap
  exact Int.add_sub_add_right l2 c l1

theorem mpembaGap_mono_l2 {l1 a b : Int} (h : a <= b) : mpembaGap l1 a <= mpembaGap l1 b :=
  Int.sub_le_sub_right h l1

theorem mpembaGap_anti_l1 {a b l2 : Int} (h : a <= b) : mpembaGap b l2 <= mpembaGap a l2 :=
  Int.sub_le_sub_left h l2

theorem mpembaGap_add_chain (l1 l2 l3 : Int) :
    mpembaGap l1 l2 + mpembaGap l2 l3 = mpembaGap l1 l3 := by
  unfold mpembaGap
  rw [Int.add_comm (l2 - l1) (l3 - l2)]
  rw [@Int.sub_eq_add_neg l3 l2, @Int.sub_eq_add_neg l2 l1, @Int.sub_eq_add_neg l3 l1]
  rw [Int.add_assoc l3 (-l2) (l2 + -l1), <- Int.add_assoc (-l2) l2 (-l1), Int.add_left_neg, Int.zero_add]

theorem superrad_rate_scale {g n : Int} (hg : 0 <= g) (hn : 0 <= n) : 0 <= g * n :=
  Int.mul_nonneg hg hn

theorem dissTrace3_zero_kap (r11 r22 : Int) : dissTrace3 0 r11 r22 = 0 :=
  dissTrace3_zero 0 r11 r22

theorem dissTrace3_zero_state (kap : Int) : dissTrace3 kap 0 0 = 0 :=
  dissTrace3_zero kap 0 0

theorem commDiag_anti (a b : Int) : commDiag a b = -(commDiag b a) := by
  unfold commDiag
  rw [Int.neg_sub (b * a) (a * b), Int.mul_comm a b, Int.mul_comm b a]

theorem lindblad_sq_nonneg (c : Int) : 0 <= c * c := by
  cases (inferInstance : Decidable (0 <= c)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem dissTrace3_sample : dissTrace3 3 4 5 = 0 := rfl

theorem mpembaGap_sample : mpembaGap 2 7 = 5 := rfl

theorem commDiag_sample : commDiag 6 7 = 0 := rfl

theorem topLoss_sample : -(2 * 1 * 5) <= 0 := by decide

end MpembaSuperradiantLindbladDecay
