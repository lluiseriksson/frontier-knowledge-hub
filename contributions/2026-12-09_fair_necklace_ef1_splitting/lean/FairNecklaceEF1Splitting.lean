-- FairNecklaceEF1Splitting.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09956

namespace FairNecklaceEF1Splitting

def isEF1Pair (vA vB mA mB : Int) : Prop :=
  vB <= vA + mB ∧ vA <= vB + mA

def swapA (vA x y : Int) : Int := vA - x + y

def swapB (vB x y : Int) : Int := vB - y + x

def fracHalfGap (s1 s2 : Int) : Int := s1 - s2

theorem swap_conserves_total_value (vA vB x y : Int) :
    swapA vA x y + swapB vB x y = vA + vB := by
  dsimp [swapA, swapB]
  simp only [Int.sub_eq_add_neg]
  have ha : vA + -x + y + (vB + -y + x) = (vA + vB) + (-x + x) + (y + -y) := by ac_rfl
  rw [ha, Int.add_left_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem swap_diff_formula (vA vB x y : Int) :
    swapA vA x y - swapB vB x y = (vA - vB) - 2 * (x - y) := by
  dsimp [swapA, swapB]
  have h2 : 2 * (x - y) = (x - y) + (x - y) := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul]
  rw [h2]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  ac_rfl

theorem isEF1Pair_equal_bundles (v mA mB : Int) (ha : 0 <= mA) (hb : 0 <= mB) :
    isEF1Pair v v mA mB :=
  ⟨by simpa [Int.add_zero] using Int.add_le_add_left hb v,
   by simpa [Int.add_zero] using Int.add_le_add_left ha v⟩

theorem isEF1Pair_symm (vA vB mA mB : Int) (h : isEF1Pair vA vB mA mB) :
    isEF1Pair vB vA mB mA :=
  ⟨h.2, h.1⟩

theorem isEF1Pair_monotone_max (vA vB mA1 mA2 mB1 mB2 : Int)
    (ha : mA1 <= mA2) (hb : mB1 <= mB2) (h : isEF1Pair vA vB mA1 mB1) :
    isEF1Pair vA vB mA2 mB2 :=
  ⟨Int.le_trans h.1 (Int.add_le_add_left hb vA),
   Int.le_trans h.2 (Int.add_le_add_left ha vB)⟩

theorem exchange_bound_preserves_ef1_right (vA vB x y : Int)
    (h1 : 0 <= vA - vB) (h2 : vA - vB <= x - y) (hy : 0 <= y) :
    swapB vB x y - swapA vA x y <= 2 * x := by
  have hd : swapB vB x y - swapA vA x y = -(swapA vA x y - swapB vB x y) := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]
  rw [hd, swap_diff_formula]
  rw [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have hneg : -(vA - vB) <= 0 := Int.neg_nonpos_of_nonneg h1
  have h2y : 0 <= 2 * y := Int.mul_nonneg (by decide : (0 : Int) <= 2) hy
  have hxy : 2 * (x - y) <= 2 * x := by
    rw [Int.mul_sub]
    have hm : -(2 * y) <= 0 := Int.neg_nonpos_of_nonneg h2y
    rw [Int.sub_eq_add_neg]
    simpa [Int.add_zero] using Int.add_le_add_left hm (2 * x)
  have _ := h2
  have hs := Int.add_le_add hneg hxy
  simpa [Int.zero_add] using hs

theorem exchange_bound_lower_flip (vA vB x y : Int) (h2 : vA - vB <= x - y) :
    swapA vA x y - swapB vB x y <= -(x - y) := by
  rw [swap_diff_formula]
  have h2x : 2 * (x - y) = (x - y) + (x - y) := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul]
  rw [h2x, Int.sub_eq_add_neg, Int.neg_add, ← Int.add_assoc]
  have hle : vA - vB + -(x - y) <= 0 := by
    have hs := Int.add_le_add_right h2 (-(x - y))
    rw [Int.add_right_neg] at hs
    exact hs
  have ha := Int.add_le_add_right hle (-(x - y))
  simpa [Int.zero_add] using ha

theorem swapA_step_diff (vA x y : Int) :
    swapA vA x y - vA = y - x := by
  dsimp [swapA]
  simp only [Int.sub_eq_add_neg]
  have ha : vA + -x + y + -vA = (vA + -vA) + (y + -x) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add]

theorem swapB_step_diff (vB x y : Int) :
    swapB vB x y - vB = x - y := by
  dsimp [swapB]
  simp only [Int.sub_eq_add_neg]
  have ha : vB + -y + x + -vB = (vB + -vB) + (x + -y) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add]

theorem swapA_monotone_y (vA x y1 y2 : Int) (h : y1 <= y2) :
    swapA vA x y1 <= swapA vA x y2 :=
  Int.add_le_add_left h (vA - x)

theorem swapA_antitone_x (vA x1 x2 y : Int) (h : x1 <= x2) :
    swapA vA x2 y <= swapA vA x1 y := by
  dsimp [swapA]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_right (Int.add_le_add_left (Int.neg_le_neg h) vA) y

theorem color_count_even_half (c : Int) : 2 * c - c = c := by
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [c2, Int.add_mul, Int.one_mul, Int.add_sub_cancel]

theorem t3_ef1_sample_check :
    isEF1Pair 15 14 9 8 ∧ isEF1Pair 16 14 7 8 := by
  exact ⟨⟨by decide, by decide⟩, ⟨by decide, by decide⟩⟩

theorem t2_ef1_sample_check : isEF1Pair 19 17 8 7 := by
  exact ⟨by decide, by decide⟩

theorem necklace_two_color_even_sum : 6 + 4 = (10 : Int) := rfl

theorem swap_self_identity (vA x : Int) : swapA vA x x = vA := by
  dsimp [swapA]
  rw [Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]

theorem fracHalfGap_shift (s1 s2 c : Int) :
    fracHalfGap (s1 + c) (s2 + c) = fracHalfGap s1 s2 := by
  dsimp [fracHalfGap]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  have ha : s1 + c + (-s2 + -c) = (s1 + -s2) + (c + -c) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_zero]

theorem fracHalfGap_antisymm (s1 s2 : Int) :
    fracHalfGap s2 s1 = -fracHalfGap s1 s2 := by
  dsimp [fracHalfGap]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem single_cut_bisection_gap_bound (a b m : Int) (h1 : a - b <= m) (h2 : b - a <= m) :
    a <= b + m ∧ b <= a + m := by
  have step1 : a <= b + m := by
    have ha := Int.add_le_add_right h1 b
    rw [Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero, Int.add_comm] at ha
    exact ha
  have step2 : b <= a + m := by
    have ha := Int.add_le_add_right h2 a
    rw [Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero, Int.add_comm] at ha
    exact ha
  exact ⟨step1, step2⟩

theorem beads_01_ef1_zero_gap : 3 - 3 = (0 : Int) := rfl

end FairNecklaceEF1Splitting
