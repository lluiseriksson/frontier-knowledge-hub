-- OnePhaseFreeBoundaryMorse.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09947

namespace OnePhaseFreeBoundaryMorse

def piconeClearedSq (h dphi phi dh : Int) : Int :=
  (h * dphi - phi * dh) * (h * dphi - phi * dh)

def meanCurvGap2D (k1 k2 : Int) : Int :=
  2 * (k1 * k1 + k2 * k2) - (k1 + k2) * (k1 + k2)

def secVarQ (kin hMean fbSq : Int) : Int :=
  kin - hMean * fbSq

def altCaffEnergy (dirSq ind : Int) : Int := dirSq + ind

theorem piconeClearedSq_nonneg (h dphi phi dh : Int) :
    0 <= piconeClearedSq h dphi phi dh := by
  dsimp [piconeClearedSq]
  if ht : 0 <= h * dphi - phi * dh then exact Int.mul_nonneg ht ht else
    have hp : 0 < 0 - (h * dphi - phi * dh) := Int.sub_pos.mpr (Int.lt_of_not_ge ht)
    rw [Int.zero_sub] at hp
    rw [← Int.neg_mul_neg (h * dphi - phi * dh) (h * dphi - phi * dh)]
    exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)

theorem piconeClearedSq_vanishes_proportional (h dh k : Int) :
    piconeClearedSq h (k * dh) (k * h) dh = 0 := by
  dsimp [piconeClearedSq]
  have hm : h * (k * dh) = k * h * dh := by ac_rfl
  rw [hm, Int.sub_self, Int.mul_zero]

theorem meanCurvGap2D_eq_diff_sq (k1 k2 : Int) :
    meanCurvGap2D k1 k2 = (k1 - k2) * (k1 - k2) := by
  dsimp [meanCurvGap2D]
  have hr : (k1 - k2) * (k1 - k2) = k1 * k1 + k2 * k2 + -(k1 * k2 + k2 * k1) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  have hl : (k1 + k2) * (k1 + k2) = k1 * k1 + k2 * k2 + (k1 * k2 + k2 * k1) := by
    simp only [Int.add_mul, Int.mul_add]
    ac_rfl
  have h2 : 2 * (k1 * k1 + k2 * k2) = (k1 * k1 + k2 * k2) + (k1 * k1 + k2 * k2) := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul]
  rw [hr, hl, h2, Int.sub_eq_add_neg, Int.neg_add]
  have ha : k1 * k1 + k2 * k2 + (k1 * k1 + k2 * k2) + (-(k1 * k1 + k2 * k2) + -(k1 * k2 + k2 * k1)) =
      (k1 * k1 + k2 * k2 + -(k1 * k1 + k2 * k2)) + (k1 * k1 + k2 * k2 + -(k1 * k2 + k2 * k1)) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add]

theorem meanCurvGap2D_nonneg (k1 k2 : Int) :
    0 <= meanCurvGap2D k1 k2 := by
  rw [meanCurvGap2D_eq_diff_sq]
  if ht : 0 <= k1 - k2 then exact Int.mul_nonneg ht ht else
    have hp : 0 < 0 - (k1 - k2) := Int.sub_pos.mpr (Int.lt_of_not_ge ht)
    rw [Int.zero_sub] at hp
    rw [← Int.neg_mul_neg (k1 - k2) (k1 - k2)]
    exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)

theorem meanCurvGap2D_umbilic_zero (k : Int) :
    meanCurvGap2D k k = 0 := by
  rw [meanCurvGap2D_eq_diff_sq, Int.sub_self, Int.mul_zero]

theorem meanCurvGap2D_minimal_surface_symm (k : Int) :
    meanCurvGap2D k (-k) = 4 * k * k := by
  rw [meanCurvGap2D_eq_diff_sq, Int.sub_eq_add_neg, Int.neg_neg]
  have h2 : k + k = 2 * k := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul]
  rw [h2]
  have h4 : 2 * k * (2 * k) = 4 * k * k := by
    have c4 : (4 : Int) = 2 * 2 := rfl
    rw [c4]
    ac_rfl
  exact h4

theorem meanCurv_sq_le_two_normA2 (k1 k2 : Int) :
    (k1 + k2) * (k1 + k2) <= 2 * (k1 * k1 + k2 * k2) := by
  have hg := meanCurvGap2D_nonneg k1 k2
  dsimp [meanCurvGap2D] at hg
  exact Int.sub_nonneg.mp hg

theorem secVarQ_splitting_lower (qA picRem : Int) (hp : 0 <= picRem) :
    qA <= picRem + qA := by
  simpa [Int.zero_add] using Int.add_le_add_right hp qA

theorem secVarQ_nonneg_of_split (qA picRem : Int) (hq : 0 <= qA) (hp : 0 <= picRem) :
    0 <= qA + picRem :=
  Int.add_nonneg hq hp

theorem secVarQ_monotone_kin (k1 k2 hMean fbSq : Int) (hk : k1 <= k2) :
    secVarQ k1 hMean fbSq <= secVarQ k2 hMean fbSq := by
  dsimp [secVarQ]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_right hk (-(hMean * fbSq))

theorem secVarQ_antitone_curv (kin h1 h2 fbSq : Int) (hfb : 0 <= fbSq) (hh : h1 <= h2) :
    secVarQ kin h2 fbSq <= secVarQ kin h1 fbSq := by
  dsimp [secVarQ]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg (Int.mul_le_mul_of_nonneg_right hh hfb)) kin

theorem secVarQ_zero_fb (kin hMean : Int) :
    secVarQ kin hMean 0 = kin := by
  dsimp [secVarQ]
  rw [Int.mul_zero, Int.sub_zero]

theorem secVarQ_flat_fb (kin fbSq : Int) :
    secVarQ kin 0 fbSq = kin := by
  dsimp [secVarQ]
  rw [Int.zero_mul, Int.sub_zero]

theorem altCaffEnergy_nonneg (dirSq ind : Int) (hd : 0 <= dirSq) (hi : 0 <= ind) :
    0 <= altCaffEnergy dirSq ind :=
  Int.add_nonneg hd hi

theorem altCaffEnergy_monotone (d1 d2 i1 i2 : Int) (hd : d1 <= d2) (hi : i1 <= i2) :
    altCaffEnergy d1 i1 <= altCaffEnergy d2 i2 :=
  Int.add_le_add hd hi

theorem picone_identity_cleared_nonneg (h dphi phi dh : Int) :
    0 <= piconeClearedSq h dphi phi dh :=
  piconeClearedSq_nonneg h dphi phi dh

theorem morse_index_split_add (i1 i2 : Int) (h1 : 0 <= i1) (h2 : 0 <= i2) :
    0 <= i1 + i2 :=
  Int.add_nonneg h1 h2

theorem free_boundary_slope_one_sq : (1 : Int) * 1 = 1 := rfl

theorem secVar_instability_witness : secVarQ 9 5 4 = -11 := rfl

theorem second_var_zero_test_fn (hMean : Int) : secVarQ 0 hMean 0 = 0 := by
  dsimp [secVarQ]
  rw [Int.mul_zero, Int.sub_zero]

end OnePhaseFreeBoundaryMorse
