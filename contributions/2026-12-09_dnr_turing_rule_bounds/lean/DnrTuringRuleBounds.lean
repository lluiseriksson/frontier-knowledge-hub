/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11089
  Chan Shue Long — DNR Turing Simulation Rule Count & Tape Cell Conservation
  (20 theorems, Init-only).
-/

namespace DnrTuringRuleBounds

def tmRuleBudget (q gam : Int) : Int := 2 * (q * gam)

def tapeCells (l r : Int) : Int := l + 1 + r

def stepRight (l r : Int) : Int := tapeCells (l + 1) (r - 1)

def stepLeft (l r : Int) : Int := tapeCells (l - 1) (r + 1)

theorem tmRuleBudget_double (q gam : Int) : tmRuleBudget q gam = q * gam + q * gam := by
  unfold tmRuleBudget
  exact Int.two_mul (q * gam)

theorem tmRuleBudget_even_gap (q gam : Int) : tmRuleBudget q gam - q * gam = q * gam := by
  rw [tmRuleBudget_double, Int.add_sub_cancel]

theorem tmRuleBudget_nonneg {q gam : Int} (hq : 0 <= q) (hg : 0 <= gam) : 0 <= tmRuleBudget q gam :=
  Int.mul_nonneg (by decide : (0 : Int) <= 2) (Int.mul_nonneg hq hg)

theorem tmRuleBudget_pos {q gam : Int} (hq : 0 < q) (hg : 0 < gam) : 0 < tmRuleBudget q gam :=
  Int.mul_pos (by decide : (0 : Int) < 2) (Int.mul_pos hq hg)

theorem tmRuleBudget_min_tm : tmRuleBudget 1 2 = 4 := rfl

theorem tmRuleBudget_utm_le {q gam : Int} (hq : 1 <= q) (hg : 2 <= gam) : 4 <= tmRuleBudget q gam := by
  unfold tmRuleBudget
  have h1 : 2 <= q * gam := by
    have t := Int.mul_le_mul hq hg (by decide : (0 : Int) <= 2) (Int.le_trans (by decide : (0 : Int) <= 1) hq)
    rw [Int.one_mul] at t
    exact t
  exact Int.mul_le_mul_of_nonneg_left h1 (by decide : (0 : Int) <= 2)

theorem tmRuleBudget_add_state (q gam : Int) :
    tmRuleBudget (q + 1) gam = tmRuleBudget q gam + 2 * gam := by
  unfold tmRuleBudget
  rw [Int.add_mul q 1 gam, Int.one_mul, Int.mul_add 2 (q * gam) gam]

theorem tmRuleBudget_add_sym (q gam : Int) :
    tmRuleBudget q (gam + 1) = tmRuleBudget q gam + 2 * q := by
  unfold tmRuleBudget
  rw [Int.mul_add q gam 1, Int.mul_one, Int.mul_add 2 (q * gam) q]

theorem tmRuleBudget_mono_q {q1 q2 gam : Int} (hq : q1 <= q2) (hg : 0 <= gam) :
    tmRuleBudget q1 gam <= tmRuleBudget q2 gam := by
  unfold tmRuleBudget
  exact Int.mul_le_mul_of_nonneg_left (Int.mul_le_mul_of_nonneg_right hq hg) (by decide : (0 : Int) <= 2)

theorem tmRuleBudget_mono_gam {q g1 g2 : Int} (hq : 0 <= q) (hg : g1 <= g2) :
    tmRuleBudget q g1 <= tmRuleBudget q g2 := by
  unfold tmRuleBudget
  exact Int.mul_le_mul_of_nonneg_left (Int.mul_le_mul_of_nonneg_left hg hq) (by decide : (0 : Int) <= 2)

theorem tapeCells_zero : tapeCells 0 0 = 1 := rfl

theorem tapeCells_symm (l r : Int) : tapeCells r l = tapeCells l r := by
  unfold tapeCells
  rw [Int.add_assoc r 1 l, Int.add_comm r (1 + l), Int.add_comm 1 l]

theorem stepRight_conserves (l r : Int) : stepRight l r = tapeCells l r := by
  unfold stepRight tapeCells
  rw [Int.add_assoc (l + 1) 1 (r - 1), @Int.sub_eq_add_neg r 1]
  rw [Int.add_comm r (-1), <- Int.add_assoc 1 (-1) r, Int.add_right_neg, Int.zero_add]

theorem stepLeft_conserves (l r : Int) : stepLeft l r = tapeCells l r := by
  unfold stepLeft tapeCells
  rw [Int.sub_add_cancel l 1, Int.add_comm r 1, <- Int.add_assoc l 1 r]

theorem stepRight_then_left (l r : Int) : tapeCells (l + 1 - 1) (r - 1 + 1) = tapeCells l r := by
  rw [Int.add_sub_cancel, Int.sub_add_cancel]

theorem tapeCells_nonneg {l r : Int} (hl : 0 <= l) (hr : 0 <= r) : 1 <= tapeCells l r := by
  unfold tapeCells
  have h1 := Int.add_le_add_right hl 1
  rw [Int.zero_add] at h1
  have h2 := Int.add_le_add h1 hr
  rw [Int.add_zero] at h2
  exact h2

theorem tapeCells_mono_l {l1 l2 r : Int} (hl : l1 <= l2) : tapeCells l1 r <= tapeCells l2 r := by
  unfold tapeCells
  exact Int.add_le_add_right (Int.add_le_add_right hl 1) r

theorem tapeCells_mono_r {l r1 r2 : Int} (hr : r1 <= r2) : tapeCells l r1 <= tapeCells l r2 := by
  unfold tapeCells
  exact Int.add_le_add_left hr (l + 1)

theorem stepRight_eq_stepLeft (l r : Int) : stepRight l r = stepLeft l r := by
  rw [stepRight_conserves, stepLeft_conserves]

theorem tmRuleBudget_comm (q gam : Int) : tmRuleBudget q gam = tmRuleBudget gam q := by
  unfold tmRuleBudget
  rw [Int.mul_comm q gam]

end DnrTuringRuleBounds
