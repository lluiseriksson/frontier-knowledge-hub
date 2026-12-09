namespace CodeRouteBenchCostRouting

def tokenCost (pIn tIn pOut tOut bias : Int) : Int := pIn * tIn + pOut * tOut + bias
def costSaving (cBase cOpt : Int) : Int := cBase - cOpt
def violationExcess (tauNum failNum : Int) : Int := tauNum - failNum
def routingScoreNum (correct : Int) : Int := correct

theorem thm01_token_cost_nonneg (hp1 : 0 ≤ pIn) (ht1 : 0 ≤ tIn)
    (hp2 : 0 ≤ pOut) (ht2 : 0 ≤ tOut) (hb : 0 ≤ bias) :
    0 ≤ tokenCost pIn tIn pOut tOut bias := by
  dsimp [tokenCost]
  exact Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg hp1 ht1) (Int.mul_nonneg hp2 ht2)) hb

theorem thm02_token_cost_monotone_in_tOut (pIn tIn bias t1 t2 : Int)
    (hp2 : 0 ≤ pOut) (ht : t1 ≤ t2) :
    tokenCost pIn tIn pOut t1 bias ≤ tokenCost pIn tIn pOut t2 bias := by
  dsimp [tokenCost]
  exact Int.add_le_add_right
    (Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left ht hp2) (pIn * tIn)) bias

theorem thm03_token_cost_monotone_in_tIn (pOut tOut bias t1 t2 : Int)
    (hp1 : 0 ≤ pIn) (ht : t1 ≤ t2) :
    tokenCost pIn t1 pOut tOut bias ≤ tokenCost pIn t2 pOut tOut bias := by
  dsimp [tokenCost]
  exact Int.add_le_add_right
    (Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left ht hp1) (pOut * tOut)) bias

theorem thm04_token_cost_monotone_in_prices (tIn tOut b1 b2 pIn1 pIn2 pOut1 pOut2 : Int)
    (ht1 : 0 ≤ tIn) (ht2 : 0 ≤ tOut)
    (hp1 : pIn1 ≤ pIn2) (hp2 : pOut1 ≤ pOut2) (hb : b1 ≤ b2) :
    tokenCost pIn1 tIn pOut1 tOut b1 ≤ tokenCost pIn2 tIn pOut2 tOut b2 := by
  dsimp [tokenCost]
  exact Int.add_le_add
    (Int.add_le_add (Int.mul_le_mul_of_nonneg_right hp1 ht1) (Int.mul_le_mul_of_nonneg_right hp2 ht2)) hb

theorem thm05_oracle_cost_le_fallback (hmin : cOpt ≤ cBase) :
    0 ≤ costSaving cBase cOpt := by
  dsimp [costSaving]
  exact Int.sub_nonneg.mpr hmin

theorem thm06_strict_saving_iff (cBase cOpt : Int) :
    cOpt < cBase → 0 < costSaving cBase cOpt := by
  dsimp [costSaving]
  exact Int.sub_pos.mpr

theorem thm07_zero_saving_at_fallback (cBase : Int) :
    costSaving cBase cBase = 0 := by
  dsimp [costSaving]
  exact Int.sub_self cBase

theorem thm08_feasible_slack_nonneg (tauNum failNum : Int) (h : failNum ≤ tauNum) :
    0 ≤ violationExcess tauNum failNum := by
  dsimp [violationExcess]
  exact Int.sub_nonneg.mpr h

theorem thm09_infeasible_slack_neg (tauNum failNum : Int) (h : tauNum < failNum) :
    violationExcess tauNum failNum < 0 := by
  dsimp [violationExcess]
  have hp : 0 < failNum - tauNum := Int.sub_pos.mpr h
  have hn := Int.neg_lt_neg hp
  have hflip : -(failNum - tauNum) = tauNum - failNum := by
    have s1 : failNum - tauNum = failNum + -tauNum := Int.sub_eq_add_neg
    have s2 : tauNum - failNum = tauNum + -failNum := Int.sub_eq_add_neg
    rw [s1, s2, Int.neg_add, Int.neg_neg, Int.add_comm (-failNum) tauNum]
  rw [Int.neg_zero, hflip] at hn
  exact hn

theorem thm10_corate_bounded (hc0 : 0 ≤ correct) (hcN : correct ≤ total) :
    0 ≤ routingScoreNum correct ∧ routingScoreNum correct ≤ total := by
  dsimp [routingScoreNum]
  exact And.intro hc0 hcN

theorem thm11_corate_monotone (h : c1 ≤ c2) :
    routingScoreNum c1 ≤ routingScoreNum c2 := h

theorem thm12_corate_zero_on_miss : routingScoreNum 0 = 0 := by rfl

theorem thm13_token_cost_add_bias (pIn tIn pOut tOut b1 b2 : Int) :
    tokenCost pIn tIn pOut tOut (b1 + b2) = tokenCost pIn tIn pOut tOut b1 + b2 := by
  dsimp [tokenCost]
  rw [← Int.add_assoc]

theorem thm14_token_cost_scale_zero_bias (k pIn tIn pOut tOut : Int) :
    tokenCost pIn (k * tIn) pOut (k * tOut) 0 = k * (pIn * tIn + pOut * tOut) := by
  dsimp [tokenCost]
  rw [Int.add_zero, Int.mul_left_comm pIn k tIn, Int.mul_left_comm pOut k tOut, ← Int.mul_add]

theorem thm15_saving_sum_telescope (c0 c1 c2 : Int) :
    costSaving c0 c1 + costSaving c1 c2 = costSaving c0 c2 := by
  dsimp [costSaving]
  have s1 : c0 - c1 = c0 + -c1 := Int.sub_eq_add_neg
  have s2 : c1 - c2 = c1 + -c2 := Int.sub_eq_add_neg
  have s3 : c0 - c2 = c0 + -c2 := Int.sub_eq_add_neg
  rw [s1, s2, s3, Int.add_assoc c0 (-c1) (c1 + -c2), ← Int.add_assoc (-c1) c1 (-c2),
      Int.add_left_neg, Int.zero_add]

theorem thm16_accepted_set_contains_fallback (fallbackCost oracleCost : Int)
    (horacle : oracleCost ≤ fallbackCost) :
    costSaving fallbackCost oracleCost ≥ 0 :=
  thm05_oracle_cost_le_fallback horacle

theorem thm17_batch_cost_sum_bound (c1 c2 maxC : Int) (h1 : c1 ≤ maxC) (h2 : c2 ≤ maxC) :
    c1 + c2 ≤ 2 * maxC := by
  have ht : (2 : Int) = 1 + 1 := by decide
  rw [ht, Int.add_mul, Int.one_mul]
  exact Int.add_le_add h1 h2

theorem thm18_fail_plus_pass_conserved (fail pass total : Int) (h : fail + pass = total) :
    fail ≤ total - pass := by
  have ha := Int.sub_le_sub_right (Int.le_of_eq h) pass
  have s1 : fail + pass - pass = fail + pass + -pass := Int.sub_eq_add_neg
  rw [s1, Int.add_assoc, Int.add_right_neg, Int.add_zero] at ha
  exact ha

theorem thm19_strict_zero_fail_meets_nonneg_tau (htau : 0 ≤ tauNum) :
    0 ≤ violationExcess tauNum 0 := by
  dsimp [violationExcess]
  rw [Int.sub_zero]
  exact htau

theorem thm20_cost_antitone_in_saving (cBase c1 c2 : Int) (h : c1 ≤ c2) :
    costSaving cBase c2 ≤ costSaving cBase c1 := by
  dsimp [costSaving]
  exact Int.sub_le_sub_left h cBase

end CodeRouteBenchCostRouting
