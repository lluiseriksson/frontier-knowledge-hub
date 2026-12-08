/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11423
  Han & Ying — Two-Photon Blockade Ultrastrong Decay & Trace Conservation
  (20 theorems, Init-only).
-/

namespace UltrastrongTwoPhotonBlockadeRates

def rateNum (gam det c : Int) : Int := gam * det * (c * c)

def popDrift (r10 r20 r21 _p0 p1 p2 : Int) : Int :=
  (r10 * p1 + r20 * p2) + (r21 * p2 - r10 * p1) + (-(r20 * p2 + r21 * p2))

def detAbs (ej ek : Int) : Int := if ek <= ej then ej - ek else ek - ej

theorem upb_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem rateNum_nonneg {gam det : Int} (hg : 0 <= gam) (hd : 0 <= det) (c : Int) :
    0 <= rateNum gam det c :=
  Int.mul_nonneg (Int.mul_nonneg hg hd) (upb_sq_nonneg c)

theorem rateNum_zero_det (gam c : Int) : rateNum gam 0 c = 0 := by
  unfold rateNum
  rw [Int.mul_zero, Int.zero_mul]

theorem rateNum_zero_c (gam det : Int) : rateNum gam det 0 = 0 := by
  unfold rateNum
  rw [Int.mul_zero, Int.mul_zero]

theorem rateNum_even_c (gam det c : Int) : rateNum gam det (-c) = rateNum gam det c := by
  unfold rateNum
  rw [Int.neg_mul_neg]

theorem rateNum_mono_gam {g1 g2 det c : Int} (hg : g1 <= g2) (hd : 0 <= det) :
    rateNum g1 det c <= rateNum g2 det c :=
  Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_right hg hd) (upb_sq_nonneg c)

theorem rateNum_mono_det {gam d1 d2 c : Int} (hg : 0 <= gam) (hd : d1 <= d2) :
    rateNum gam d1 c <= rateNum gam d2 c :=
  Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_left hd hg) (upb_sq_nonneg c)

theorem detAbs_nonneg (ej ek : Int) : 0 <= detAbs ej ek := by
  unfold detAbs
  split
  · next h => exact Int.sub_nonneg_of_le h
  · next hn => exact Int.sub_nonneg_of_le (Int.le_of_lt (Int.lt_of_not_ge hn))

theorem detAbs_zero (e : Int) : detAbs e e = 0 := by
  unfold detAbs
  split
  · exact Int.sub_self e
  · next hn => exact absurd (Int.le_refl e) hn

theorem detAbs_symm (ej ek : Int) : detAbs ej ek = detAbs ek ej := by
  unfold detAbs
  split
  · next h1 =>
    split
    · next h2 => rw [Int.le_antisymm h1 h2]
    · rfl
  · next hn1 =>
    split
    · rfl
    · next hn2 => exact absurd (Int.le_of_lt (Int.lt_of_not_ge hn1)) hn2

theorem detAbs_shift (ej ek s : Int) : detAbs (ej + s) (ek + s) = detAbs ej ek := by
  unfold detAbs
  split
  · next h1 =>
    have h2 : ek <= ej := Int.le_of_add_le_add_right h1
    split
    · exact Int.add_sub_add_right ej s ek
    · next hn => exact absurd h2 hn
  · next hn1 =>
    split
    · next h2 => exact absurd (Int.add_le_add_right h2 s) hn1
    · exact Int.add_sub_add_right ek s ej

theorem popDrift_trace_zero (r10 r20 r21 p0 p1 p2 : Int) :
    popDrift r10 r20 r21 p0 p1 p2 = 0 := by
  unfold popDrift
  have _ := p0
  rw [@Int.sub_eq_add_neg (r21 * p2) (r10 * p1)]
  rw [Int.add_assoc (r10 * p1) (r20 * p2) (r21 * p2 + -(r10 * p1))]
  rw [Int.add_comm (r21 * p2) (-(r10 * p1)), <- Int.add_assoc (r20 * p2) (-(r10 * p1)) (r21 * p2)]
  rw [Int.add_comm (r20 * p2) (-(r10 * p1)), Int.add_assoc (-(r10 * p1)) (r20 * p2) (r21 * p2)]
  rw [<- Int.add_assoc (r10 * p1) (-(r10 * p1)) (r20 * p2 + r21 * p2), Int.add_right_neg, Int.zero_add]
  rw [Int.add_right_neg]

theorem ground_gain_nonneg {r10 r20 p1 p2 : Int}
    (h1 : 0 <= r10) (h2 : 0 <= r20) (hp1 : 0 <= p1) (hp2 : 0 <= p2) :
    0 <= r10 * p1 + r20 * p2 :=
  Int.add_nonneg (Int.mul_nonneg h1 hp1) (Int.mul_nonneg h2 hp2)

theorem excited2_loss_nonpos {r20 r21 p2 : Int}
    (h1 : 0 <= r20) (h2 : 0 <= r21) (hp2 : 0 <= p2) :
    -(r20 * p2 + r21 * p2) <= 0 :=
  Int.neg_nonpos_of_nonneg (Int.add_nonneg (Int.mul_nonneg h1 hp2) (Int.mul_nonneg h2 hp2))

theorem rateNum_pos {gam det c : Int} (hg : 0 < gam) (hd : 0 < det) (hc : 0 < c) :
    0 < rateNum gam det c :=
  Int.mul_pos (Int.mul_pos hg hd) (Int.mul_pos hc hc)

theorem rateNum_scale_gam (k gam det c : Int) :
    rateNum (k * gam) det c = k * rateNum gam det c := by
  unfold rateNum
  rw [Int.mul_assoc k gam det, Int.mul_assoc k (gam * det) (c * c)]

theorem detAbs_pos_of_lt {ej ek : Int} (h : ek < ej) : 0 < detAbs ej ek := by
  unfold detAbs
  split
  · exact Int.sub_pos_of_lt h
  · next hn => exact absurd (Int.le_of_lt h) hn

theorem rateNum_sample : rateNum 2 3 4 = 96 := rfl

theorem detAbs_sample : detAbs 5 9 = 4 := rfl

theorem popDrift_sample : popDrift 2 3 5 1 2 4 = 0 := rfl

end UltrastrongTwoPhotonBlockadeRates
