/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11431
  Wang & Akleman — Calligraphic Cutting Strip Area Invariance & Blending
  (20 theorems, Init-only).
-/

namespace CalligraphicCuttingAreaInvariance

def cutArea (lam ym : Int) : Int := lam * ym

def ccSpline2 (z : Int) : Int :=
  if z <= 0 then 0 else if z <= 1 then z * z else 2 * z - 1

def colorBlend (w c0 c1 : Int) : Int := w * c0 + (1 - w) * c1

theorem cutArea_nonneg {lam ym : Int} (hl : 0 <= lam) (hy : 0 <= ym) :
    0 <= cutArea lam ym := Int.mul_nonneg hl hy

theorem cutArea_zero_lam (ym : Int) : cutArea 0 ym = 0 := Int.zero_mul ym

theorem cutArea_add_height (lam y1 y2 : Int) :
    cutArea lam (y1 + y2) = cutArea lam y1 + cutArea lam y2 :=
  Int.mul_add lam y1 y2

theorem cutArea_mono_lam {l1 l2 ym : Int} (hl : l1 <= l2) (hy : 0 <= ym) :
    cutArea l1 ym <= cutArea l2 ym := Int.mul_le_mul_of_nonneg_right hl hy

theorem cutArea_mono_h {lam y1 y2 : Int} (hl : 0 <= lam) (hy : y1 <= y2) :
    cutArea lam y1 <= cutArea lam y2 := Int.mul_le_mul_of_nonneg_left hy hl

theorem ccSpline2_at_zero : ccSpline2 0 = 0 := rfl

theorem ccSpline2_at_one : ccSpline2 1 = 1 := rfl

theorem ccSpline2_nonneg (z : Int) : 0 <= ccSpline2 z := by
  unfold ccSpline2
  split
  · exact Int.le_refl 0
  · next hn1 =>
    have hp : 0 < z := Int.lt_of_not_ge hn1
    split
    · exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
    · next hn2 =>
      have h1 : 1 <= z := Int.le_of_lt (Int.lt_of_not_ge hn2)
      have hm := Int.mul_le_mul_of_nonneg_left h1 (by decide : (0 : Int) <= 2)
      rw [Int.mul_one] at hm
      exact Int.sub_nonneg_of_le (Int.le_trans (by decide : (1 : Int) <= 2) hm)

theorem ccSpline2_zero_of_nonpos {z : Int} (h : z <= 0) : ccSpline2 z = 0 := by
  unfold ccSpline2
  split
  · rfl
  · next hn => exact absurd h hn

theorem ccSpline2_linear_of_ge_one {z : Int} (h : 1 < z) : ccSpline2 z = 2 * z - 1 := by
  unfold ccSpline2
  split
  · next hle0 => exact absurd (Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_of_lt h)) (Int.not_lt_of_ge hle0)
  · split
    · next hle1 => exact absurd h (Int.not_lt_of_ge hle1)
    · rfl

theorem colorBlend_at_one (c0 c1 : Int) : colorBlend 1 c0 c1 = c0 := by
  unfold colorBlend
  rw [Int.one_mul, Int.sub_self, Int.zero_mul, Int.add_zero]

theorem colorBlend_at_zero (c0 c1 : Int) : colorBlend 0 c0 c1 = c1 := by
  unfold colorBlend
  rw [Int.zero_mul, Int.zero_add, Int.sub_zero, Int.one_mul]

theorem colorBlend_const (w c : Int) : colorBlend w c c = c := by
  unfold colorBlend
  rw [<- Int.add_mul w (1 - w) c, Int.add_comm w (1 - w), @Int.sub_eq_add_neg 1 w]
  rw [Int.add_assoc 1 (-w) w, Int.add_left_neg, Int.add_zero, Int.one_mul]

theorem colorBlend_lower {w c0 c1 : Int} (h0 : 0 <= w) (h1 : w <= 1) (hle : c0 <= c1) :
    c0 <= colorBlend w c0 c1 := by
  unfold colorBlend
  have hm := Int.mul_le_mul_of_nonneg_left hle (Int.sub_nonneg_of_le h1)
  have ha := Int.add_le_add_left hm (w * c0)
  rw [<- Int.add_mul w (1 - w) c0, Int.add_comm w (1 - w), @Int.sub_eq_add_neg 1 w] at ha
  rw [Int.add_assoc 1 (-w) w, Int.add_left_neg, Int.add_zero, Int.one_mul] at ha
  have _ := h0
  exact ha

theorem colorBlend_upper {w c0 c1 : Int} (h0 : 0 <= w) (h1 : w <= 1) (hle : c0 <= c1) :
    colorBlend w c0 c1 <= c1 := by
  unfold colorBlend
  have hm := Int.mul_le_mul_of_nonneg_left hle h0
  have ha := Int.add_le_add_right hm ((1 - w) * c1)
  rw [<- Int.add_mul w (1 - w) c1, Int.add_comm w (1 - w), @Int.sub_eq_add_neg 1 w] at ha
  rw [Int.add_assoc 1 (-w) w, Int.add_left_neg, Int.add_zero, Int.one_mul] at ha
  have _ := h1
  exact ha

theorem rejoin_gap_conserve (f lam2 : Int) : (f + lam2) - 2 * lam2 = f - lam2 := by
  rw [Int.two_mul lam2, @Int.sub_eq_add_neg (f + lam2) (lam2 + lam2), @Int.neg_add lam2 lam2]
  rw [Int.add_assoc f lam2 (-lam2 + -lam2), <- Int.add_assoc lam2 (-lam2) (-lam2), Int.add_right_neg, Int.zero_add]
  exact (@Int.sub_eq_add_neg f lam2).symm

theorem perp_thick_le_lam {lam dy L : Int} (hl : 0 <= lam) (hd : dy <= L) :
    lam * dy <= lam * L := Int.mul_le_mul_of_nonneg_left hd hl

theorem cutArea_sample : cutArea 3 10 = 30 := rfl

theorem ccSpline2_sample2 : ccSpline2 2 = 3 := rfl

theorem colorBlend_sample : colorBlend 0 40 200 = 200 := rfl

end CalligraphicCuttingAreaInvariance
