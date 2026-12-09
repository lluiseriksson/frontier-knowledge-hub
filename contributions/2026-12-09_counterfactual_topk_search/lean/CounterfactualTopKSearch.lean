-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace CounterfactualTopKSearch

def branchGain (qMax qBase : Int) : Int := qMax - qBase

theorem gain_nonneg_of_max (qMax qBase : Int) (h : qBase <= qMax) :
    0 <= branchGain qMax qBase := Int.sub_nonneg.mpr h

theorem gain_zero_when_optimal_selected (qOpt : Int) :
    branchGain qOpt qOpt = 0 := Int.sub_self qOpt

theorem gain_monotone_in_best_alt (q1 q2 qBase : Int) (h : q1 <= q2) :
    branchGain q1 qBase <= branchGain q2 qBase := by
  unfold branchGain
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_right h (-qBase)

theorem gain_antitone_in_base (qMax b1 b2 : Int) (h : b1 <= b2) :
    branchGain qMax b2 <= branchGain qMax b1 := by
  unfold branchGain
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg h) qMax

theorem topk_swap_regret_bound (gStar gHat gHatEst gStarEst r : Int)
    (hs : gStar <= gStarEst + r)
    (hh : gHatEst <= gHat + r)
    (hsel : gStarEst <= gHatEst) :
    gStar - gHat <= 2 * r := by
  have h1 : gStar <= gHat + (r + r) := by
    have ha := Int.le_trans hs (Int.add_le_add_right hsel r)
    have hb := Int.le_trans ha (Int.add_le_add_right hh r)
    rw [Int.add_assoc gHat r r] at hb
    exact hb
  rw [← Int.two_mul r] at h1
  have hsub := Int.add_le_add_right h1 (-gHat)
  have hs0 : gStar - gHat = gStar + -gHat := Int.sub_eq_add_neg
  rw [Int.add_comm gHat (2 * r), Int.add_assoc (2 * r) gHat (-gHat),
    Int.add_right_neg gHat, Int.add_zero, ← hs0] at hsub
  exact hsub

theorem topk_pair_regret_sum (reg1 reg2 r : Int)
    (h1 : reg1 <= 2 * r) (h2 : reg2 <= 2 * r) :
    reg1 + reg2 <= 4 * r := by
  have hadd := Int.add_le_add h1 h2
  rw [← Int.add_mul] at hadd
  have hf : (2 : Int) + 2 = 4 := by decide
  rw [hf] at hadd
  exact hadd

theorem simple_regret_nonneg (vStar vHat : Int) (h : vHat <= vStar) :
    0 <= vStar - vHat := Int.sub_nonneg.mpr h

theorem exact_probes_zero_regret (vStar : Int) :
    vStar - vStar = 0 := Int.sub_self vStar

def probeBudget (kBranches nProbes : Int) : Int := kBranches * nProbes

theorem probe_budget_linear_in_k (k1 k2 n : Int) :
    probeBudget (k1 + k2) n = probeBudget k1 n + probeBudget k2 n :=
  Int.add_mul k1 k2 n

theorem probe_budget_monotone (k n1 n2 : Int) (hk : 0 <= k) (hn : n1 <= n2) :
    probeBudget k n1 <= probeBudget k n2 :=
  Int.mul_le_mul_of_nonneg_left hn hk

def hoeffdingDenom (n : Int) : Int := 2 * n

theorem hoeffding_denom_pos (n : Int) (hn : 0 < n) :
    0 < hoeffdingDenom n :=
  Int.mul_pos (by decide : (0 : Int) < 2) hn

theorem greedy_selection_dominates_unselected (gSelected gOther : Int) (h : gOther <= gSelected) :
    0 <= gSelected - gOther := Int.sub_nonneg.mpr h

theorem regret_zero_under_zero_radius (reg r : Int) (h0 : 0 <= reg) (hr : reg <= 2 * r) (hz : r = 0) :
    reg = 0 := by
  rw [hz, Int.mul_zero] at hr
  exact Int.le_antisymm hr h0

def counterfactualShift (g1 g2 d : Int) : Int := (g1 + d) - (g2 + d)

theorem counterfactual_gain_translation_invariant (qMax qBase c : Int) :
    branchGain (qMax + c) (qBase + c) = branchGain qMax qBase := by
  unfold branchGain
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add,
    Int.add_assoc qMax c (-qBase + -c), Int.add_left_comm c (-qBase) (-c),
    Int.add_right_neg c, Int.add_zero]

theorem two_step_allocation_monotone (g1 g2 g3 : Int) (h1 : g1 <= g2) (h2 : g2 <= g3) :
    g1 <= g3 := Int.le_trans h1 h2

theorem horizon_split_sum (a1 a2 b1 b2 : Int) :
    (a1 + a2) + (b1 + b2) = (a1 + b1) + (a2 + b2) := by
  simp only [Int.add_assoc, Int.add_left_comm]

theorem branch_budget_bounded_by_horizon (k tLen : Int) (h : k <= tLen) :
    0 <= tLen - k := Int.sub_nonneg.mpr h

theorem uniform_recovery_two_point_max (e1 e2 r : Int) (h1 : e1 <= r) (h2 : e2 <= r) :
    (if e1 < e2 then e2 else e1) <= r := by
  split
  · exact h2
  · exact h1

theorem counterfactual_shift_cancels (g1 g2 d : Int) :
    counterfactualShift g1 g2 d = g1 - g2 := by
  unfold counterfactualShift
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add,
    Int.add_assoc g1 d (-g2 + -d), Int.add_left_comm d (-g2) (-d),
    Int.add_right_neg d, Int.add_zero]

theorem concrete_topk_regret_check :
    branchGain 9 5 = 4 ∧ probeBudget 2 10 = 20 := by
  decide

end CounterfactualTopKSearch
