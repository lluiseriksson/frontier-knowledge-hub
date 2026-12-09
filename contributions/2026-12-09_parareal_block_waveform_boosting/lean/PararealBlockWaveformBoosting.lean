-- PararealBlockWaveformBoosting.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.10072

namespace PararealBlockWaveformBoosting

def pararealStep (gNext fCur gCur : Int) : Int :=
  gNext + fCur - gCur

def hessianSplitL (hBlk lam : Int) : Int := hBlk + lam

def hessianSplitR (lam hOff : Int) : Int := lam - hOff

def bridgeNum (fVal delta u uNext fEnd : Int) : Int :=
  fVal * delta + u * (uNext - fEnd)

theorem parareal_exact_when_coarse_eq_fine (gNext fCur : Int) :
    pararealStep gNext fCur fCur = gNext := by
  dsimp [pararealStep]
  rw [Int.sub_eq_add_neg, Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem parareal_fixed_point_identity (gVal fVal uNext : Int)
    (hfix : uNext = pararealStep gVal fVal gVal) :
    uNext = fVal := by
  dsimp [pararealStep] at hfix
  rw [hfix, Int.sub_eq_add_neg]
  have ha : gVal + fVal + -gVal = (gVal + -gVal) + fVal := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add]

theorem parareal_error_cancellation (gNext fExact fCur gExact gCur : Int) :
    pararealStep gNext fCur gCur - fExact =
      (gNext - gExact) + (fCur - fExact) - (gCur - gExact) := by
  dsimp [pararealStep]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have ha : (gNext + -gExact) + (fCur + -fExact) + (-gCur + gExact) =
      (gNext + fCur + -gCur) + -fExact + (gExact + -gExact) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_zero]

theorem parareal_zero_residual_at_converged (gNext fCur gCur uNext : Int)
    (h1 : gNext = gCur) (h2 : uNext = fCur) :
    pararealStep gNext fCur gCur = uNext := by
  dsimp [pararealStep]
  rw [h1, h2, Int.sub_eq_add_neg]
  have ha : gCur + fCur + -gCur = (gCur + -gCur) + fCur := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add]

theorem nilpotent_sweep_horizon_pos (q l : Int) (hq : l + 1 <= q) :
    1 <= q - l := by
  have hs := Int.sub_nonneg.mpr hq
  have heq : q - (l + 1) + 1 = q - l := by
    rw [Int.sub_eq_add_neg, Int.neg_add, Int.sub_eq_add_neg]
    have ha : q + (-l + -1) + 1 = (q + -l) + (-1 + 1) := by ac_rfl
    rw [ha, Int.add_left_neg, Int.add_zero]
  have h1 := Int.add_le_add_right hs 1
  rw [Int.zero_add, heq] at h1
  exact h1

theorem nilpotent_prefix_covered (q l idx : Int) (hq : l + 1 <= q) (hidx : idx <= l) :
    idx < q :=
  Int.le_trans (Int.add_le_add_right hidx 1) hq

theorem nilpotent_sweep_step_increase (q : Int) :
    q < q + 1 := by
  have h : (q : Int) + 1 <= q + 1 := Int.le_refl (q + 1)
  exact h

theorem hessian_split_exact_identity (hBlk hOff lam : Int) :
    hessianSplitL hBlk lam - hessianSplitR lam hOff = hBlk + hOff := by
  dsimp [hessianSplitL, hessianSplitR]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have ha : hBlk + lam + (-lam + hOff) = (hBlk + hOff) + (lam + -lam) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_zero]

theorem hessian_split_diagonal_pure (hBlk lam : Int) :
    hessianSplitL hBlk lam - hessianSplitR lam 0 = hBlk := by
  have h := hessian_split_exact_identity hBlk 0 lam
  rwa [Int.add_zero] at h

theorem hessian_split_shift_invariance (hBlk hOff lam1 lam2 : Int) :
    hessianSplitL hBlk lam1 - hessianSplitR lam1 hOff =
      hessianSplitL hBlk lam2 - hessianSplitR lam2 hOff := by
  rw [hessian_split_exact_identity, hessian_split_exact_identity]

theorem bridge_left_endpoint (fVal delta uNext fEnd : Int) :
    bridgeNum fVal delta 0 uNext fEnd = fVal * delta := by
  dsimp [bridgeNum]
  simp

theorem bridge_right_endpoint_matched (fVal delta uNext : Int) :
    bridgeNum fVal delta delta uNext fVal = uNext * delta := by
  dsimp [bridgeNum]
  rw [Int.mul_sub, Int.mul_comm delta uNext, Int.mul_comm delta fVal]
  rw [Int.sub_eq_add_neg]
  have ha : fVal * delta + (uNext * delta + -(fVal * delta)) =
      uNext * delta + (fVal * delta + -(fVal * delta)) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_zero]

theorem bridge_jump_decomposition (fVal delta uNext fEnd : Int) :
    bridgeNum fVal delta delta uNext fEnd - fVal * delta = delta * (uNext - fEnd) := by
  dsimp [bridgeNum]
  rw [Int.sub_eq_add_neg]
  have ha : fVal * delta + delta * (uNext - fEnd) + -(fVal * delta) =
      (fVal * delta + -(fVal * delta)) + delta * (uNext - fEnd) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add]

theorem boosting_step_accumulation (theta lamSum : Int) :
    theta + lamSum = lamSum + theta :=
  Int.add_comm theta lamSum

theorem total_steps_partition (M L : Int) (hM : 0 <= M) (hL : 0 <= L) :
    0 <= M * L :=
  Int.mul_nonneg hM hL

theorem subinterval_end_matches_total (j L : Int) :
    j * L + L = (j + 1) * L := by
  rw [Int.add_mul, Int.one_mul]

theorem geometric_contraction_step_nonneg (g err : Int) (hg : 0 <= g) (herr : 0 <= err) :
    0 <= g * err :=
  Int.mul_nonneg hg herr

theorem geometric_sum_monotone (acc term : Int) (hterm : 0 <= term) :
    acc <= acc + term := by
  have h := Int.add_le_add_left hterm acc
  rwa [Int.add_zero] at h

theorem sweep_count_at_least_one (L : Int) (hL : 0 <= L) :
    1 <= L + 1 := by
  have h := Int.add_le_add_right hL 1
  rwa [Int.zero_add] at h

theorem error_sum_split (e1 e2 : Int) (h1 : 0 <= e1) (h2 : 0 <= e2) :
    0 <= e1 + e2 :=
  Int.add_nonneg h1 h2

end PararealBlockWaveformBoosting
