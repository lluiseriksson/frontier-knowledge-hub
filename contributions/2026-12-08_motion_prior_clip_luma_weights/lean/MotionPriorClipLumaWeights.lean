/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11311
  Zhang et al. — Motion Prior Clipped Weights & Rec.601 Luminance Conservation
  (20 theorems, Init-only).
-/

namespace MotionPriorClipLumaWeights

def luma1000 (r g b : Int) : Int := 299 * r + 587 * g + 114 * b

def clipU (x u : Int) : Int := if x <= 0 then 0 else if u <= x then u else x

def motionW (al w : Int) : Int := al * w

theorem luma_coeffs_sum : 299 + 587 + 114 = (1000 : Int) := rfl

theorem luma1000_uniform_gray (c : Int) : luma1000 c c c = 1000 * c := by
  unfold luma1000
  rw [<- Int.add_mul 299 587 c, <- Int.add_mul (299 + 587) 114 c]
  rfl

theorem luma1000_nonneg {r g b : Int} (hr : 0 <= r) (hg : 0 <= g) (hb : 0 <= b) :
    0 <= luma1000 r g b :=
  Int.add_nonneg
    (Int.add_nonneg (Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 299)) hr)
                    (Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 587)) hg))
    (Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 114)) hb)

theorem luma1000_mono_g {r g1 g2 b : Int} (hg : g1 <= g2) :
    luma1000 r g1 b <= luma1000 r g2 b :=
  Int.add_le_add_right
    (Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hg (Int.le_of_lt (by decide : (0 : Int) < 587))) (299 * r))
    (114 * b)

theorem luma1000_le_max {r g b m : Int} (hr : r <= m) (hg : g <= m) (hb : b <= m) :
    luma1000 r g b <= 1000 * m := by
  unfold luma1000
  have h1 := Int.mul_le_mul_of_nonneg_left hr (Int.le_of_lt (by decide : (0 : Int) < 299))
  have h2 := Int.mul_le_mul_of_nonneg_left hg (Int.le_of_lt (by decide : (0 : Int) < 587))
  have h3 := Int.mul_le_mul_of_nonneg_left hb (Int.le_of_lt (by decide : (0 : Int) < 114))
  have hs := Int.add_le_add (Int.add_le_add h1 h2) h3
  rw [<- Int.add_mul 299 587 m, <- Int.add_mul (299 + 587) 114 m] at hs
  have h1000 : (299 : Int) + 587 + 114 = 1000 := rfl
  rw [h1000] at hs
  exact hs

theorem clipU_nonneg {x u : Int} (hu : 0 <= u) : 0 <= clipU x u := by
  unfold clipU
  split
  · exact Int.le_refl 0
  · next hnx =>
    split
    · exact hu
    · exact Int.le_of_lt (Int.lt_of_not_ge hnx)

theorem clipU_le_u {x u : Int} (hu : 0 <= u) : clipU x u <= u := by
  unfold clipU
  split
  · exact hu
  · split
    · exact Int.le_refl u
    · next hnu => exact Int.le_of_lt (Int.lt_of_not_ge hnu)

theorem clipU_zero (u : Int) : clipU 0 u = 0 := rfl

theorem clipU_self {x u : Int} (h0 : 0 <= x) (hu : x <= u) : clipU x u = x := by
  unfold clipU
  split
  · next hle => exact Int.le_antisymm h0 hle
  · split
    · next hux => exact Int.le_antisymm hux hu
    · rfl

theorem clipU_idem {x u : Int} (hu : 0 <= u) : clipU (clipU x u) u = clipU x u :=
  clipU_self (clipU_nonneg hu) (clipU_le_u hu)

theorem clipU_mono {a b u : Int} (h : a <= b) (hu : 0 <= u) : clipU a u <= clipU b u := by
  unfold clipU
  split
  · split
    · exact Int.le_refl 0
    · next hnb =>
      split
      · exact hu
      · exact Int.le_of_lt (Int.lt_of_not_ge hnb)
  · next hna =>
    split
    · next hua =>
      split
      · next hb0 => exact absurd (Int.lt_of_lt_of_le (Int.lt_of_not_ge hna) (Int.le_trans h hb0)) (Int.lt_irrefl 0)
      · split
        · exact Int.le_refl u
        · next hnub => exact absurd (Int.le_trans hua h) hnub
    · next hnua =>
      split
      · next hb0 => exact absurd (Int.lt_of_lt_of_le (Int.lt_of_not_ge hna) (Int.le_trans h hb0)) (Int.lt_irrefl 0)
      · split
        · exact Int.le_of_lt (Int.lt_of_not_ge hnua)
        · exact h

theorem motionW_nonneg {al w : Int} (ha : 0 <= al) (hw : 0 <= w) : 0 <= motionW al w :=
  Int.mul_nonneg ha hw

theorem motionW_zero_alpha (w : Int) : motionW 0 w = 0 := Int.zero_mul w

theorem motionW_full_alpha (w : Int) : motionW 1 w = w := Int.one_mul w

theorem motionW_le_w {al w : Int} (ha : al <= 1) (hw : 0 <= w) : motionW al w <= w := by
  unfold motionW
  have h := Int.mul_le_mul_of_nonneg_right ha hw
  rw [Int.one_mul] at h
  exact h

theorem motionW_mono_alpha {a1 a2 w : Int} (ha : a1 <= a2) (hw : 0 <= w) :
    motionW a1 w <= motionW a2 w := Int.mul_le_mul_of_nonneg_right ha hw

theorem luma1000_sample_gray : luma1000 1 1 1 = 1000 := rfl

theorem luma1000_sample_mix : luma1000 1 2 3 = 1815 := rfl

theorem clipU_sample : clipU 7 5 = 5 := rfl

theorem motionW_sample : motionW 3 4 = 12 := rfl

end MotionPriorClipLumaWeights
