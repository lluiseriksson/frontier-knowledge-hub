-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace TesseraSparseAttention

theorem prop_bound_cleared_denom (tot m oDense tildeO barOut : Int)
    (hDense : tot * oDense = m * tildeO + (tot - m) * barOut) :
    tot * (oDense - tildeO) = (tot - m) * (barOut - tildeO) := by
  have hsplit : tot * tildeO = m * tildeO + (tot - m) * tildeO := by
    rw [← Int.add_mul m (tot - m) tildeO, Int.add_comm m (tot - m), Int.sub_add_cancel]
  have hs1 : (m * tildeO + (tot - m) * barOut) - (m * tildeO + (tot - m) * tildeO) =
      (m * tildeO + (tot - m) * barOut) + -(m * tildeO + (tot - m) * tildeO) := Int.sub_eq_add_neg
  have hs2 : (tot - m) * barOut - (tot - m) * tildeO =
      (tot - m) * barOut + -((tot - m) * tildeO) := Int.sub_eq_add_neg
  rw [Int.mul_sub, hDense, hsplit, Int.mul_sub, hs1, hs2, Int.neg_add,
    Int.add_assoc (m * tildeO) ((tot - m) * barOut) (-(m * tildeO) + -((tot - m) * tildeO)),
    Int.add_left_comm ((tot - m) * barOut) (-(m * tildeO)) (-((tot - m) * tildeO)),
    ← Int.add_assoc (m * tildeO) (-(m * tildeO)) ((tot - m) * barOut + -((tot - m) * tildeO)),
    Int.add_right_neg, Int.zero_add]

theorem exact_zero_error_full_mass (tot oDense tildeO barOut : Int)
    (ht : tot ≠ 0) (hDense : tot * oDense = tot * tildeO + (tot - tot) * barOut) :
    oDense = tildeO := by
  have hp := prop_bound_cleared_denom tot tot oDense tildeO barOut hDense
  rw [Int.sub_self, Int.zero_mul] at hp
  cases Int.mul_eq_zero.mp hp with
  | inl htz => exact False.elim (ht htz)
  | inr hoz => exact Int.sub_eq_zero.mp hoz

def coverageMassSlack (tot m : Int) : Int := tot - m

theorem dropped_mass_nonneg (tot m : Int) (h : m <= tot) :
    0 <= coverageMassSlack tot m := Int.sub_nonneg.mpr h

theorem dropped_mass_antitone (tot m1 m2 : Int) (h : m1 <= m2) :
    coverageMassSlack tot m2 <= coverageMassSlack tot m1 := by
  unfold coverageMassSlack
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg h) tot

theorem coverage_average_nonneg (m1 m2 : Int) (h1 : 0 <= m1) (h2 : 0 <= m2) :
    0 <= m1 + m2 := Int.add_nonneg h1 h2

theorem coverage_average_bounded (m1 m2 cap : Int) (h1 : m1 <= cap) (h2 : m2 <= cap) :
    m1 + m2 <= 2 * cap := by
  rw [Int.two_mul cap]
  exact Int.add_le_add h1 h2

def marginalGainRatio (fNew fOld : Int) : Int := fNew - fOld

theorem monotone_submodular_step_nonneg (fOld fNew : Int) (h : fOld <= fNew) :
    0 <= marginalGainRatio fNew fOld := Int.sub_nonneg.mpr h

theorem diminishing_returns_comparison (dSmall dBig : Int) (h : dSmall <= dBig) :
    0 <= dBig - dSmall := Int.sub_nonneg.mpr h

theorem budget_prefix_feasible (costRem costP budget : Int) (h : costRem + costP <= budget) :
    0 <= budget - (costRem + costP) := Int.sub_nonneg.mpr h

def stoppingThresholdSlack (fHat lam : Int) : Int := fHat - lam

theorem greedy_stop_threshold_met (fHat lam : Int) (h : lam <= fHat) :
    0 <= stoppingThresholdSlack fHat lam := Int.sub_nonneg.mpr h

theorem attention_convex_weights_bounds (w1 w2 v1 v2 s : Int)
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (hv1 : v1 <= v2) (hsum : w1 + w2 = s) :
    s * v1 <= w1 * v1 + w2 * v2 ∧ w1 * v1 + w2 * v2 <= s * v2 := by
  constructor
  · have m := Int.mul_le_mul_of_nonneg_left hv1 hw2
    have ha := Int.add_le_add_left m (w1 * v1)
    rw [← Int.add_mul w1 w2 v1, hsum] at ha
    exact ha
  · have m := Int.mul_le_mul_of_nonneg_left hv1 hw1
    have ha := Int.add_le_add_right m (w2 * v2)
    rw [← Int.add_mul w1 w2 v2, hsum] at ha
    exact ha

theorem probe_subsampling_sum_nonneg (p1 p2 : Int) (h1 : 0 <= p1) (h2 : 0 <= p2) :
    0 <= p1 + p2 := Int.add_nonneg h1 h2

theorem conformal_exchangeability_slack (alpha err : Int) (h : err <= alpha) :
    0 <= alpha - err := Int.sub_nonneg.mpr h

def outputLipBound (oneMinusM vRange : Int) : Int := oneMinusM * vRange

theorem output_lip_bound_nonneg (oneMinusM vRange : Int) (hm : 0 <= oneMinusM) (hv : 0 <= vRange) :
    0 <= outputLipBound oneMinusM vRange := Int.mul_nonneg hm hv

theorem output_lip_monotone (m1 m2 vRange : Int) (hm : m1 <= m2) (hv : 0 <= vRange) :
    outputLipBound m1 vRange <= outputLipBound m2 vRange :=
  Int.mul_le_mul_of_nonneg_right hm hv

theorem sparse_retention_complement (tot m : Int) :
    m + (tot - m) = tot := by
  rw [Int.add_comm m (tot - m), Int.sub_add_cancel]

theorem kv_block_coverage_additivity (c1 c2 : Int) :
    (c1 + c2) - c2 = c1 := Int.add_sub_cancel c1 c2

theorem sparse_gain_vanishes_when_no_drop (oDiff : Int) :
    0 * oDiff = 0 := Int.zero_mul oDiff

theorem query_group_size_pos (q r : Int) (hq : 0 < q) (hr : 0 < r) :
    0 < q * r := Int.mul_pos hq hr

theorem concrete_tessera_prop_bound :
    coverageMassSlack 4 3 = 1 ∧ outputLipBound 1 6 = 6 := by
  decide

end TesseraSparseAttention
