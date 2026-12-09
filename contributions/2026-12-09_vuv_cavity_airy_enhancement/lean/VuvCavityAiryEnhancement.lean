/-
  arXiv:2612.10887 — 229Th VUV Optical Cavity Airy Resonance & Lossless Enhancement Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace VuvCavityAiryEnhancement

def airyDen (fSq4 sinSq : Int) : Int := 1 + fSq4 * sinSq

def enhNum (xr : Int) : Int := 1 - xr * xr

def enhDen (x : Int) : Int := (1 - x) * (1 - x)

def finesseDen (u : Int) : Int := 1 - u * u

theorem vuv_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem airyDen_ge_one {fSq4 sinSq : Int} (hf : 0 <= fSq4) (hs : 0 <= sinSq) :
    1 <= airyDen fSq4 sinSq := by
  unfold airyDen
  have h := Int.add_le_add_left (Int.mul_nonneg hf hs) 1
  rw [Int.add_zero] at h
  exact h

theorem airyDen_pos {fSq4 sinSq : Int} (hf : 0 <= fSq4) (hs : 0 <= sinSq) :
    0 < airyDen fSq4 sinSq :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (airyDen_ge_one hf hs)

theorem airyDen_resonance (fSq4 : Int) : airyDen fSq4 0 = 1 := by
  unfold airyDen
  rw [Int.mul_zero, Int.add_zero]

theorem airyDen_zero_finesse (sinSq : Int) : airyDen 0 sinSq = 1 := by
  unfold airyDen
  rw [Int.zero_mul, Int.add_zero]

theorem airyDen_mono_detune {fSq4 s1 s2 : Int} (hf : 0 <= fSq4) (hs : s1 <= s2) :
    airyDen fSq4 s1 <= airyDen fSq4 s2 := by
  unfold airyDen
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hs hf) 1

theorem airyDen_mono_finesse {f1 f2 sinSq : Int} (hs : 0 <= sinSq) (hf : f1 <= f2) :
    airyDen f1 sinSq <= airyDen f2 sinSq := by
  unfold airyDen
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hf hs) 1

theorem enhNum_factor (xr : Int) : enhNum xr = (1 - xr) * (1 + xr) := by
  unfold enhNum
  rw [Int.sub_mul 1 xr (1 + xr), Int.one_mul, Int.mul_add xr 1 xr, Int.mul_one]
  rw [@Int.sub_eq_add_neg (1 + xr) (xr + xr * xr), @Int.neg_add xr (xr * xr)]
  rw [Int.add_assoc 1 xr (-xr + -(xr * xr)), <- Int.add_assoc xr (-xr) (-(xr * xr))]
  rw [Int.add_right_neg, Int.zero_add, <- @Int.sub_eq_add_neg 1 (xr * xr)]

theorem enhNum_nonneg {xr : Int} (h0 : -1 <= xr) (h1 : xr <= 1) : 0 <= enhNum xr := by
  rw [enhNum_factor]
  have hp : 0 <= 1 + xr := by
    have ha := Int.add_le_add_left h0 1
    rw [Int.add_right_neg] at ha
    exact ha
  exact Int.mul_nonneg (Int.sub_nonneg_of_le h1) hp

theorem enhNum_ge_losslessDen {xr : Int} (h0 : 0 <= xr) (h1 : xr <= 1) :
    enhDen xr <= enhNum xr := by
  rw [enhNum_factor]
  unfold enhDen
  have hle : 1 - xr <= 1 + xr := by
    rw [@Int.sub_eq_add_neg 1 xr]
    exact Int.add_le_add_left (Int.le_trans (Int.neg_nonpos_of_nonneg h0) h0) 1
  exact Int.mul_le_mul_of_nonneg_left hle (Int.sub_nonneg_of_le h1)

theorem enhNum_zero_eq : enhNum 0 = 1 := rfl

theorem enhNum_even (xr : Int) : enhNum (-xr) = enhNum xr := by
  unfold enhNum
  rw [Int.neg_mul_neg]

theorem enhDen_nonneg (x : Int) : 0 <= enhDen x := vuv_sq_nonneg (1 - x)

theorem enhDen_pos {x : Int} (hx : x < 1) : 0 < enhDen x :=
  Int.mul_pos (Int.sub_pos.mpr hx) (Int.sub_pos.mpr hx)

theorem enhDen_zero_x : enhDen 0 = 1 := rfl

theorem enhDen_anti_unit {x1 x2 : Int} (hx : x1 <= x2) (h2 : x2 <= 1) :
    enhDen x2 <= enhDen x1 := by
  unfold enhDen
  have hsub : 1 - x2 <= 1 - x1 := by
    rw [@Int.sub_eq_add_neg 1 x2, @Int.sub_eq_add_neg 1 x1]
    exact Int.add_le_add_left (Int.neg_le_neg hx) 1
  exact Int.mul_le_mul hsub hsub (Int.sub_nonneg_of_le h2) (Int.le_trans (Int.sub_nonneg_of_le h2) hsub)

theorem enhDen_loss_ge {xr xt : Int} (hr0 : 0 <= xr) (hr1 : xr <= 1) (ht1 : xt <= 1) :
    enhDen xr <= enhDen (xr * xt) := by
  apply enhDen_anti_unit _ hr1
  have h := Int.mul_le_mul_of_nonneg_left ht1 hr0
  rw [Int.mul_one] at h
  exact h

theorem finesseDen_pos {u : Int} (h0 : 0 <= u) (h1 : u < 1) : 0 < finesseDen u := by
  unfold finesseDen
  change 0 < enhNum u
  rw [enhNum_factor]
  have hp : 0 < 1 + u := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (by
    have h := Int.add_le_add_left h0 1
    rw [Int.add_zero] at h
    exact h)
  exact Int.mul_pos (Int.sub_pos.mpr h1) hp

theorem finesseDen_anti_u {u1 u2 : Int} (h0 : 0 <= u1) (hu : u1 <= u2) :
    finesseDen u2 <= finesseDen u1 := by
  unfold finesseDen
  rw [@Int.sub_eq_add_neg 1 (u2 * u2), @Int.sub_eq_add_neg 1 (u1 * u1)]
  exact Int.add_le_add_left (Int.neg_le_neg (Int.mul_le_mul hu hu h0 (Int.le_trans h0 hu))) 1

theorem finesseDen_zero : finesseDen 0 = 1 := rfl

end VuvCavityAiryEnhancement
