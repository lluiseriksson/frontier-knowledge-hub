/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11465
  Bkakria — Stateful Threshold Hash-Based Signatures & WOTS+ Checksum
  (20 theorems, Init-only).
-/

namespace WinternitzChecksumIncomparability

def wotsSum2 (b m0 m1 : Int) : Int := 2 * b - (m0 + m1)

def wotsSum3 (b m0 m1 m2 : Int) : Int := 3 * b - (m0 + m1 + m2)

def bindCap (qNum dH : Int) : Int := if dH <= qNum then dH else qNum

theorem wotsSum2_nonneg {b m0 m1 : Int} (h0 : m0 <= b) (h1 : m1 <= b) :
    0 <= wotsSum2 b m0 m1 := by
  unfold wotsSum2
  rw [Int.two_mul b]
  exact Int.sub_nonneg_of_le (Int.add_le_add h0 h1)

theorem wotsSum2_zero_all (b : Int) : wotsSum2 b b b = 0 := by
  unfold wotsSum2
  rw [Int.two_mul b, Int.sub_self]

theorem wotsSum2_max (b : Int) : wotsSum2 b 0 0 = 2 * b := by
  unfold wotsSum2
  rw [Int.add_zero, Int.sub_zero]

theorem wotsSum2_anti_m0 {b a1 a2 m1 : Int} (h : a1 <= a2) :
    wotsSum2 b a2 m1 <= wotsSum2 b a1 m1 :=
  Int.sub_le_sub_left (Int.add_le_add_right h m1) (2 * b)

theorem wotsSum2_anti_m1 {b m0 a1 a2 : Int} (h : a1 <= a2) :
    wotsSum2 b m0 a2 <= wotsSum2 b m0 a1 :=
  Int.sub_le_sub_left (Int.add_le_add_left h m0) (2 * b)

theorem wotsSum2_anti_pair {b a1 a2 b1 b2 : Int} (h1 : a1 <= a2) (h2 : b1 <= b2) :
    wotsSum2 b a2 b2 <= wotsSum2 b a1 b1 :=
  Int.sub_le_sub_left (Int.add_le_add h1 h2) (2 * b)

theorem wots_checksum_strict_drop2 {b a1 a2 b1 b2 : Int}
    (h1 : a1 <= a2) (h2 : b1 < b2) :
    wotsSum2 b a2 b2 < wotsSum2 b a1 b1 := by
  unfold wotsSum2
  have ha := Int.add_lt_add_of_le_of_lt h1 h2
  rw [@Int.sub_eq_add_neg (2 * b) (a2 + b2), @Int.sub_eq_add_neg (2 * b) (a1 + b1)]
  exact Int.add_lt_add_left (Int.neg_lt_neg ha) (2 * b)

theorem wotsSum3_nonneg {b m0 m1 m2 : Int} (h0 : m0 <= b) (h1 : m1 <= b) (h2 : m2 <= b) :
    0 <= wotsSum3 b m0 m1 m2 := by
  unfold wotsSum3
  have h3 : (3 : Int) * b = b + b + b := by
    have h21 : (3 : Int) = 2 + 1 := rfl
    rw [h21, Int.add_mul 2 1 b, Int.one_mul, Int.two_mul b]
  rw [h3]
  exact Int.sub_nonneg_of_le (Int.add_le_add (Int.add_le_add h0 h1) h2)

theorem wotsSum3_anti_m0 {b a1 a2 m1 m2 : Int} (h : a1 <= a2) :
    wotsSum3 b a2 m1 m2 <= wotsSum3 b a1 m1 m2 :=
  Int.sub_le_sub_left (Int.add_le_add_right (Int.add_le_add_right h m1) m2) (3 * b)

theorem wotsSum3_zero_all (b : Int) : wotsSum3 b b b b = 0 := by
  unfold wotsSum3
  have h3 : (3 : Int) * b = b + b + b := by
    have h21 : (3 : Int) = 2 + 1 := rfl
    rw [h21, Int.add_mul 2 1 b, Int.one_mul, Int.two_mul b]
  rw [h3, Int.sub_self]

theorem bindCap_le_dH (qNum dH : Int) : bindCap qNum dH <= dH := by
  unfold bindCap
  split
  · exact Int.le_refl dH
  · next hn => exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem bindCap_le_q (qNum dH : Int) : bindCap qNum dH <= qNum := by
  unfold bindCap
  split
  · next h => exact h
  · exact Int.le_refl qNum

theorem bindCap_nonneg {qNum dH : Int} (hq : 0 <= qNum) (hd : 0 <= dH) :
    0 <= bindCap qNum dH := by
  unfold bindCap
  split
  · exact hd
  · exact hq

theorem bindCap_mono_q {q1 q2 dH : Int} (h : q1 <= q2) :
    bindCap q1 dH <= bindCap q2 dH := by
  unfold bindCap
  split
  · next h1 =>
    split
    · exact Int.le_refl dH
    · next hn2 => exact absurd (Int.le_trans h1 h) hn2
  · next hn1 =>
    split
    · next _h2 => exact Int.le_of_lt (Int.lt_of_not_ge hn1)
    · exact h

theorem wotsSum2_mono_b {b1 b2 m0 m1 : Int} (h : b1 <= b2) :
    wotsSum2 b1 m0 m1 <= wotsSum2 b2 m0 m1 :=
  Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left h (by decide : (0 : Int) <= 2)) _

theorem wotsSum2_symm_m (b m0 m1 : Int) : wotsSum2 b m0 m1 = wotsSum2 b m1 m0 := by
  unfold wotsSum2
  rw [Int.add_comm m0 m1]

theorem wots_checksum_pos_nonzero {b m0 m1 : Int} (h0 : m0 <= b) (h1 : m1 < b) :
    0 < wotsSum2 b m0 m1 := by
  unfold wotsSum2
  rw [Int.two_mul b]
  exact Int.sub_pos_of_lt (Int.add_lt_add_of_le_of_lt h0 h1)

theorem wotsSum2_sample : wotsSum2 3 1 2 = 3 := rfl

theorem wotsSum3_sample : wotsSum3 3 1 2 0 = 6 := rfl

theorem bindCap_sample : bindCap 20 16 = 16 := rfl

end WinternitzChecksumIncomparability
