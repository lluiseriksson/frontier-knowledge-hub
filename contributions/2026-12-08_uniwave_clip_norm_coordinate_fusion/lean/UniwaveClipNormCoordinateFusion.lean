/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11656
  Miao et al. — UniWAVE: Unifying World as Video for Embodied Intelligence
  (20 theorems, Init-only).
-/

namespace UniwaveClipNormCoordinateFusion

def clipBound (x lo hi : Int) : Int :=
  if x <= lo then lo else if hi <= x then hi else x

def bipolarNum (xc lo hi : Int) : Int :=
  2 * (xc - lo) - (hi - lo)

def fuseNum (wh wv qh qv : Int) : Int := wh * qh + wv * qv

theorem clipBound_ge_lo {x lo hi : Int} (h : lo <= hi) : lo <= clipBound x lo hi := by
  unfold clipBound
  split
  · exact Int.le_refl lo
  · next hn =>
    split
    · exact h
    · exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem clipBound_le_hi {x lo hi : Int} (h : lo <= hi) : clipBound x lo hi <= hi := by
  unfold clipBound
  split
  · exact h
  · next _ =>
    split
    · exact Int.le_refl hi
    · next hn => exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem clipBound_in_range {x lo hi : Int} (h1 : lo <= x) (h2 : x <= hi) :
    clipBound x lo hi = x := by
  unfold clipBound
  split
  · next hx => exact Int.le_antisymm h1 hx
  · next _ =>
    split
    · next hx2 => exact Int.le_antisymm hx2 h2
    · rfl

theorem clipBound_at_lo (lo hi : Int) : clipBound lo lo hi = lo := by
  unfold clipBound
  split
  · rfl
  · next hn => exact absurd (Int.le_refl lo) hn

theorem clipBound_at_hi {lo hi : Int} (h : lo <= hi) : clipBound hi lo hi = hi :=
  clipBound_in_range h (Int.le_refl hi)

theorem bipolarNum_at_lo (lo hi : Int) : bipolarNum lo lo hi = -(hi - lo) := by
  unfold bipolarNum
  rw [Int.sub_self lo, Int.mul_zero, Int.zero_sub]

theorem bipolarNum_at_hi (lo hi : Int) : bipolarNum hi lo hi = hi - lo := by
  unfold bipolarNum
  rw [Int.two_mul (hi - lo), Int.add_sub_cancel]

theorem bipolarNum_lower {xc lo hi : Int} (hlo : lo <= xc) :
    -(hi - lo) <= bipolarNum xc lo hi := by
  unfold bipolarNum
  have h1 : 0 <= 2 * (xc - lo) := Int.mul_nonneg (by decide) (Int.sub_nonneg_of_le hlo)
  rw [@Int.sub_eq_add_neg (2 * (xc - lo)) (hi - lo)]
  have h := Int.add_le_add_right h1 (-(hi - lo))
  rw [Int.zero_add] at h
  exact h

theorem bipolarNum_upper {xc lo hi : Int} (hhi : xc <= hi) :
    bipolarNum xc lo hi <= hi - lo := by
  unfold bipolarNum
  have h1 : xc - lo <= hi - lo := Int.sub_le_sub_right hhi lo
  have h2 : 2 * (xc - lo) <= 2 * (hi - lo) := Int.mul_le_mul_of_nonneg_left h1 (by decide)
  have h3 := Int.sub_le_sub_right h2 (hi - lo)
  rw [Int.two_mul (hi - lo), Int.add_sub_cancel] at h3
  exact h3

theorem bipolarNum_mono {x1 x2 lo hi : Int} (h : x1 <= x2) :
    bipolarNum x1 lo hi <= bipolarNum x2 lo hi := by
  unfold bipolarNum
  exact Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_right h lo) (by decide)) (hi - lo)

theorem fuseNum_diag (wh wv q : Int) : fuseNum wh wv q q = (wh + wv) * q := by
  unfold fuseNum
  exact (Int.add_mul wh wv q).symm

theorem fuseNum_lower {wh wv qh qv m : Int}
    (hh : 0 <= wh) (hv : 0 <= wv) (h1 : m <= qh) (h2 : m <= qv) :
    (wh + wv) * m <= fuseNum wh wv qh qv := by
  rw [<- fuseNum_diag wh wv m]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left h1 hh) (Int.mul_le_mul_of_nonneg_left h2 hv)

theorem fuseNum_upper {wh wv qh qv u : Int}
    (hh : 0 <= wh) (hv : 0 <= wv) (h1 : qh <= u) (h2 : qv <= u) :
    fuseNum wh wv qh qv <= (wh + wv) * u := by
  rw [<- fuseNum_diag wh wv u]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left h1 hh) (Int.mul_le_mul_of_nonneg_left h2 hv)

theorem fuseNum_swap (wh wv qh qv : Int) : fuseNum wh wv qh qv = fuseNum wv wh qv qh :=
  Int.add_comm (wh * qh) (wv * qv)

theorem fuseNum_zero_left (wv qh qv : Int) : fuseNum 0 wv qh qv = wv * qv := by
  unfold fuseNum
  rw [Int.zero_mul, Int.zero_add]

theorem fuseNum_zero_right (wh qh qv : Int) : fuseNum wh 0 qh qv = wh * qh := by
  unfold fuseNum
  rw [Int.zero_mul, Int.add_zero]

theorem uw_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg : 0 <= -u := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm : 0 <= (-u) * (-u) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem fuseNum_prec_nonneg (sh sv qh qv : Int) (hqh : 0 <= qh) (hqv : 0 <= qv) :
    0 <= fuseNum (sh * sh) (sv * sv) qh qv :=
  Int.add_nonneg (Int.mul_nonneg (uw_sq_nonneg sh) hqh) (Int.mul_nonneg (uw_sq_nonneg sv) hqv)

theorem bipolarNum_sample : bipolarNum 2 (-2) 6 = 0 := rfl

theorem fuseNum_sample : fuseNum 9 16 1 2 = 41 := rfl

end UniwaveClipNormCoordinateFusion
