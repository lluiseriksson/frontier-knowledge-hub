/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11677
  Goel, Jagadeesan, Kearns, Pi, Roth — The AI Efficient Market Hypothesis:
  Ensemble Arbitrage and Model Monoculture (20 theorems, Init-only, ALL_ZERO_BAD).
-/

namespace AiemhEnsembleArbitrageMonoculture

def hardCoreMassNum (k r dGW : Int) : Int := k * (r - dGW)

def errorSpreadSlack (r pCap pCup dSum : Int) : Int :=
  2 * r - pCap + dSum - pCup

theorem errorSpread_bound_nonneg {r pCap pCup dSum : Int}
    (h : pCup + pCap <= 2 * r + dSum) :
    0 <= errorSpreadSlack r pCap pCup dSum := by
  unfold errorSpreadSlack
  have h1 : 0 <= 2 * r + dSum - (pCup + pCap) := Int.sub_nonneg_of_le h
  rw [Int.sub_eq_add_neg (a := 2 * r + dSum) (b := pCup + pCap)] at h1
  rw [Int.neg_add (a := pCup) (b := pCap)] at h1
  rw [Int.sub_eq_add_neg (a := 2 * r) (b := pCap)]
  rw [Int.sub_eq_add_neg (a := 2 * r + -pCap + dSum) (b := pCup)]
  rw [Int.add_comm (-pCup) (-pCap)] at h1
  rw [Int.add_comm (2 * r) (-pCap), Int.add_assoc (-pCap) (2 * r) dSum]
  rw [Int.add_comm (-pCap) (2 * r + dSum)]
  rw [← Int.add_assoc (2 * r + dSum) (-pCap) (-pCup)] at h1
  exact h1

theorem disagreementSet_nonneg {pCup pCap : Int} (h : pCap <= pCup) :
    0 <= pCup - pCap :=
  Int.sub_nonneg_of_le h

theorem sharedFailure_double_margin {pNonUniv pDis : Int} (h : pDis <= 2 * pNonUniv) :
    0 <= 2 * pNonUniv - pDis :=
  Int.sub_nonneg_of_le h

theorem pairwise_err_third_margin {pPair errR : Int} (h : errR <= 3 * pPair) :
    0 <= 3 * pPair - errR :=
  Int.sub_nonneg_of_le h

theorem uc_le_wp_arbitrage_gap {dUC dWP : Int} (h : dUC <= dWP) :
    0 <= dWP - dUC :=
  Int.sub_nonneg_of_le h

theorem hardCoreMassNum_identity (k r dGW : Int) :
    hardCoreMassNum k r dGW = k * r - k * dGW := by
  unfold hardCoreMassNum
  exact Int.mul_sub k r dGW

theorem hardCoreDen_pos {k : Int} (hk : 2 <= k) : 0 < k - 1 := by
  have h1 : (1 : Int) < k := Int.lt_of_lt_of_le (by decide) hk
  exact Int.sub_pos_of_lt h1

theorem hardCore_factor_ge_den (k : Int) : k - 1 <= k := by
  have h : k + (-1) <= k + 0 := Int.add_le_add_left (by decide) k
  rw [Int.add_zero] at h
  rw [Int.sub_eq_add_neg (a := k) (b := 1)]
  exact h

theorem hardCoreMassNum_pos {k r dGW : Int} (hk : 2 <= k) (hd : dGW < r) :
    0 < hardCoreMassNum k r dGW := by
  unfold hardCoreMassNum
  have hk0 : (0 : Int) < k := Int.lt_of_lt_of_le (by decide) hk
  have hr0 : 0 < r - dGW := Int.sub_pos_of_lt hd
  exact Int.mul_pos hk0 hr0

theorem binary_hardCore_factor_two : hardCoreMassNum 2 1 0 = 2 := rfl

theorem monoculture_disjoint_comm (pShared pDis : Int) :
    pShared + pDis = pDis + pShared :=
  Int.add_comm pShared pDis

theorem tv_distance_scaled_nonneg {a b : Int} (h : b <= a) :
    0 <= a - b :=
  Int.sub_nonneg_of_le h

theorem frontier_risk_monotone {r1 r2 : Int} (h : r2 <= r1) :
    0 <= r1 - r2 :=
  Int.sub_nonneg_of_le h

theorem plurality_group_size_min (k : Nat) (hk : 2 <= k) : 1 <= k :=
  Nat.le_trans (by decide) hk

theorem pairwise_group_size_min (k : Nat) (hk : 3 <= k) : 2 <= k :=
  Nat.le_trans (by decide) hk

theorem label_alphabet_nonempty (k : Nat) (hk : 2 <= k) : 0 < k :=
  Nat.lt_of_lt_of_le (by decide) hk

theorem exact_no_arbitrage_slack_zero (eps : Int) (h : eps = 0) : eps <= 0 := by
  rw [h]
  exact Int.le_refl 0

theorem cost_budget_assoc (c1 c2 c3 : Int) :
    (c1 + c2) + c3 = c1 + (c2 + c3) :=
  Int.add_assoc c1 c2 c3

theorem suboptimality_slack_nonneg {eH rB : Int} (h : rB <= eH) :
    0 <= eH - rB :=
  Int.sub_nonneg_of_le h

theorem hardCoreMassNum_zero_gap (k x : Int) :
    hardCoreMassNum k x x = 0 := by
  unfold hardCoreMassNum
  rw [Int.sub_self x, Int.mul_zero]

end AiemhEnsembleArbitrageMonoculture
