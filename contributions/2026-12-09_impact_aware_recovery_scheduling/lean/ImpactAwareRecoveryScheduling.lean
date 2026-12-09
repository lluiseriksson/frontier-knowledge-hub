-- ImpactAwareRecoveryScheduling.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.10057

namespace ImpactAwareRecoveryScheduling

def marginalImpact (lBefore lAfter : Int) : Int := lBefore - lAfter

def clampedPos (x : Int) : Int := if 0 <= x then x else 0

def twoTaskCql (di ci dj cj : Int) : Int := (di + dj) * ci + dj * cj

def pairSwapGap (di ci dj cj : Int) : Int :=
  twoTaskCql di ci dj cj - twoTaskCql dj cj di ci

theorem marginalImpact_zero_same (l : Int) : marginalImpact l l = 0 :=
  Int.sub_self l

theorem marginalImpact_nonneg_of_improvement (lBefore lAfter : Int) (h : lAfter <= lBefore) :
    0 <= marginalImpact lBefore lAfter :=
  Int.sub_nonneg.mpr h

theorem marginalImpact_telescoping (l0 l1 l2 : Int) :
    marginalImpact l0 l1 + marginalImpact l1 l2 = marginalImpact l0 l2 := by
  dsimp [marginalImpact]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have ha : (l0 + -l1) + (l1 + -l2) = l0 + (-l1 + l1) + -l2 := by ac_rfl
  rw [ha, Int.add_left_neg, Int.add_zero]

theorem marginalImpact_antisymm (a b : Int) :
    marginalImpact a b = -marginalImpact b a := by
  dsimp [marginalImpact]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem clampedPos_nonneg (x : Int) : 0 <= clampedPos x := by
  dsimp [clampedPos]
  split
  · assumption
  · exact Int.le_refl 0

theorem clampedPos_id_of_nonneg (x : Int) (hx : 0 <= x) : clampedPos x = x := by
  dsimp [clampedPos]
  split
  · rfl
  · rename_i hn; exact absurd hx hn

theorem clampedPos_zero_of_nonpos (x : Int) (hx : x <= 0) : clampedPos x = 0 := by
  dsimp [clampedPos]
  split
  · rename_i hp; exact Int.le_antisymm hx hp
  · rfl

theorem clampedPos_monotone (x y : Int) (h : x <= y) : clampedPos x <= clampedPos y := by
  dsimp [clampedPos]
  split
  · rename_i hx
    split
    · exact h
    · rename_i hny; exact absurd (Int.le_trans hx h) hny
  · rename_i hnx
    split
    · assumption
    · exact Int.le_refl 0

theorem twoTaskCql_expand (di ci dj cj : Int) :
    twoTaskCql di ci dj cj = di * ci + dj * ci + dj * cj := by
  dsimp [twoTaskCql]
  rw [Int.add_mul]

theorem pairSwapGap_identity (di ci dj cj : Int) :
    pairSwapGap di ci dj cj = ci * dj - cj * di := by
  dsimp [pairSwapGap, twoTaskCql]
  rw [Int.add_mul, Int.add_mul, Int.sub_eq_add_neg, Int.neg_add, Int.neg_add, Int.sub_eq_add_neg]
  have ha : di * ci + dj * ci + dj * cj + (-(dj * cj) + -(di * cj) + -(di * ci)) =
      (di * ci + -(di * ci)) + (dj * cj + -(dj * cj)) + dj * ci + -(di * cj) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_right_neg, Int.zero_add, Int.zero_add,
      Int.mul_comm dj ci, Int.mul_comm di cj]

theorem smith_swap_optimal (di ci dj cj : Int) (h : cj * di <= ci * dj) :
    twoTaskCql dj cj di ci <= twoTaskCql di ci dj cj := by
  have hgap : pairSwapGap di ci dj cj = ci * dj - cj * di := pairSwapGap_identity di ci dj cj
  have hnn : 0 <= twoTaskCql di ci dj cj - twoTaskCql dj cj di ci := by
    show 0 <= pairSwapGap di ci dj cj
    rw [hgap]
    exact Int.sub_nonneg.mpr h
  exact Int.sub_nonneg.mp hnn

theorem smith_swap_symmetric_zero_gap (di ci : Int) :
    pairSwapGap di ci di ci = 0 :=
  Int.sub_self (twoTaskCql di ci di ci)

theorem twoTaskCql_nonneg (di ci dj cj : Int) (hdi : 0 <= di) (hci : 0 <= ci) (hdj : 0 <= dj) (hcj : 0 <= cj) :
    0 <= twoTaskCql di ci dj cj := by
  dsimp [twoTaskCql]
  exact Int.add_nonneg (Int.mul_nonneg (Int.add_nonneg hdi hdj) hci) (Int.mul_nonneg hdj hcj)

theorem twoTaskCql_monotone_impact (d1 d2 ci dj cj : Int) (hci : 0 <= ci) (hle : d1 <= d2) :
    twoTaskCql d1 ci dj cj <= twoTaskCql d2 ci dj cj := by
  dsimp [twoTaskCql]
  have hs := Int.add_le_add_right hle dj
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_right hs hci) (dj * cj)

theorem twoTaskCql_monotone_cost (di c1 c2 dj cj : Int) (hdi : 0 <= di + dj) (hc : c1 <= c2) :
    twoTaskCql di c1 dj cj <= twoTaskCql di c2 dj cj := by
  dsimp [twoTaskCql]
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hc hdi) (dj * cj)

theorem zero_cost_task_first (di ci dj : Int) (hci : 0 <= ci) (hdj : 0 <= dj) :
    twoTaskCql dj 0 di ci <= twoTaskCql di ci dj 0 := by
  dsimp [twoTaskCql]
  rw [Int.mul_zero, Int.zero_add, Int.mul_zero, Int.add_zero]
  rw [Int.add_mul]
  have hm : 0 <= dj * ci := Int.mul_nonneg hdj hci
  have ha := Int.add_le_add_left hm (di * ci)
  rwa [Int.add_zero] at ha

theorem zero_impact_task_last (ci dj cj : Int) (hci : 0 <= ci) (hdj : 0 <= dj) :
    twoTaskCql dj cj 0 ci <= twoTaskCql 0 ci dj cj := by
  dsimp [twoTaskCql]
  rw [Int.add_zero, Int.zero_add, Int.zero_mul, Int.add_zero]
  have hm : 0 <= dj * ci := Int.mul_nonneg hdj hci
  have ha := Int.add_le_add_right hm (dj * cj)
  rwa [Int.zero_add] at ha

theorem cleared_ratio_antisymm (d1 c1 d2 c2 : Int) (h1 : d1 * c2 <= d2 * c1) :
    0 <= d2 * c1 - d1 * c2 :=
  Int.sub_nonneg.mpr h1

theorem total_missing_impact_additive (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem zero_validation_gap_no_cql (lv : Int) :
    clampedPos (marginalImpact lv lv) = 0 := by
  rw [marginalImpact_zero_same]
  exact clampedPos_zero_of_nonpos 0 (Int.le_refl 0)

end ImpactAwareRecoveryScheduling
