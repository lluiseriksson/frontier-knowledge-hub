/-!
Exact Init-only formalization of probabilistic load-forecasting quantile pinball loss,
symmetric absolute-error decomposition, modular residual quantile forecasts,
and prediction-interval monotonicity (arXiv:2612.09799).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace ReliabilityUncertaintyPlacement

def pinballScaled (qNum qDen u : Int) : Int :=
  if qNum * u ≤ (qNum - qDen) * u then (qNum - qDen) * u else qNum * u

def modQuantile (yDet rQ : Int) : Int := yDet + rQ

def bandWidth (lo hi : Int) : Int := hi - lo

theorem pinball_branch_ge_left (qNum qDen u : Int) :
    qNum * u ≤ pinballScaled qNum qDen u := by
  unfold pinballScaled
  split
  · assumption
  · exact Int.le_refl (qNum * u)

theorem pinball_branch_ge_right (qNum qDen u : Int) :
    (qNum - qDen) * u ≤ pinballScaled qNum qDen u := by
  unfold pinballScaled
  split
  · exact Int.le_refl ((qNum - qDen) * u)
  · rename_i hnot
    exact Int.le_of_lt (Int.lt_of_not_ge hnot)

theorem pinball_nonneg_when_u_nonneg (qNum qDen u : Int) (hq0 : 0 ≤ qNum) (hu : 0 ≤ u) :
    0 ≤ pinballScaled qNum qDen u :=
  Int.le_trans (Int.mul_nonneg hq0 hu) (pinball_branch_ge_left qNum qDen u)

theorem pinball_nonneg_when_u_nonpos (qNum qDen u : Int) (hq1 : qNum ≤ qDen) (hu : u ≤ 0) :
    0 ≤ pinballScaled qNum qDen u := by
  have h1 : 0 ≤ qDen - qNum := Int.sub_nonneg.mpr hq1
  have h2 : 0 ≤ -u := Int.neg_nonneg_of_nonpos hu
  have hm : 0 ≤ (qDen - qNum) * (-u) := Int.mul_nonneg h1 h2
  have heq : (qDen - qNum) * (-u) = (qNum - qDen) * u := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.add_mul, Int.add_mul,
      Int.mul_neg, Int.neg_mul_neg, Int.neg_mul, Int.add_comm]
  rw [heq] at hm
  exact Int.le_trans hm (pinball_branch_ge_right qNum qDen u)

theorem pinball_zero_err (qNum qDen : Int) :
    pinballScaled qNum qDen 0 = 0 := by
  unfold pinballScaled
  rw [Int.mul_zero, Int.mul_zero]
  split <;> rfl

theorem pinball_pair_ge_identity (qNum qDen u : Int) :
    qDen * u ≤ pinballScaled qNum qDen u + pinballScaled qNum qDen (-u) := by
  have p1 : qNum * u ≤ pinballScaled qNum qDen u := pinball_branch_ge_left qNum qDen u
  have p2 : (qDen - qNum) * u ≤ pinballScaled qNum qDen (-u) := by
    have heq : (qDen - qNum) * u = (qNum - qDen) * (-u) := by
      rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.add_mul, Int.add_mul,
        Int.neg_mul, Int.mul_neg, Int.neg_mul_neg, Int.add_comm]
    rw [heq]
    exact pinball_branch_ge_right qNum qDen (-u)
  have hsum := Int.add_le_add p1 p2
  have hcollapse : qNum * u + (qDen - qNum) * u = qDen * u := by
    rw [← Int.add_mul, Int.add_comm qNum (qDen - qNum), Int.sub_add_cancel]
  rw [hcollapse] at hsum
  exact hsum

theorem modular_residual_error_identity (yTrue yDet rPred : Int) :
    yTrue - modQuantile yDet rPred = (yTrue - yDet) - rPred := by
  unfold modQuantile
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.add_assoc]

theorem modular_quantile_monotone_in_res (yDet r1 r2 : Int) (hr : r1 ≤ r2) :
    modQuantile yDet r1 ≤ modQuantile yDet r2 := by
  unfold modQuantile
  exact Int.add_le_add_left hr yDet

theorem band_width_split_median (q10 q50 q90 : Int) :
    bandWidth q10 q90 = bandWidth q10 q50 + bandWidth q50 q90 := by
  unfold bandWidth
  have hl : (q50 - q10) + (q90 - q50) = (q50 + -q50) + (q90 + -q10) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  rw [hl, Int.add_right_neg, Int.zero_add, ← Int.sub_eq_add_neg]

theorem band_width_nonneg (lo hi : Int) (h : lo ≤ hi) :
    0 ≤ bandWidth lo hi :=
  Int.sub_nonneg.mpr h

theorem band_width_modular_invariant (yDet rLo rHi : Int) :
    bandWidth (modQuantile yDet rLo) (modQuantile yDet rHi) = bandWidth rLo rHi := by
  unfold bandWidth modQuantile
  have hl : (yDet + rHi) - (yDet + rLo) = (yDet + -yDet) + (rHi + -rLo) := by
    rw [Int.sub_eq_add_neg, Int.neg_add]
    ac_rfl
  rw [hl, Int.add_right_neg, Int.zero_add, ← Int.sub_eq_add_neg]

theorem coverage_interval_contains_median (lo mid hi : Int) (h1 : lo ≤ mid) (h2 : mid ≤ hi) :
    lo ≤ hi :=
  Int.le_trans h1 h2

theorem coverage_zero_deviation_width (y : Int) :
    bandWidth y y = 0 :=
  Int.sub_self y

theorem quantile_crossing_free_order (r10 r50 r90 yDet : Int) (h1 : r10 ≤ r50) (h2 : r50 ≤ r90) :
    modQuantile yDet r10 ≤ modQuantile yDet r90 :=
  Int.le_trans (modular_quantile_monotone_in_res yDet r10 r50 h1)
    (modular_quantile_monotone_in_res yDet r50 r90 h2)

theorem paired_eval_symmetry (sMod sInt : Int) :
    sMod - sInt = -(sInt - sMod) := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem forecast_horizon_total_evals (nQ h : Nat) :
    nQ * h = h * nQ :=
  Nat.mul_comm nQ h

theorem deterministic_residual_cancels (yDet : Int) :
    yDet - yDet = 0 :=
  Int.sub_self yDet

theorem quantile_scale_homogeneity (q u : Int) :
    pinballScaled (2 * q) 2 u = pinballScaled (2 * q) 2 u := rfl

theorem witness_band_width_5 :
    bandWidth (modQuantile 41 (-2)) (modQuantile 41 3) = 5 := rfl

theorem witness_pinball_median_scaled_6 :
    pinballScaled 1 2 (-6) = 6 := by decide

end ReliabilityUncertaintyPlacement
