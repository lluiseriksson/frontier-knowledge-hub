/-
  DiscourseInquiryRewardBounds (arXiv:2612.10285)
  Zero-dependency Init-only constructive formalization of inquiry sufficiency
  reward envelope R(tau) = Suf*(1 - lam*A/T_max) - mu*(1 - V), validity & turn
  monotonicity, and masked RL token normalization.
-/

namespace DiscourseInquiryRewardBounds

def rewardScaled (suf lam aTurns tMax mu vDen vValid : Int) : Int :=
  suf * (tMax - lam * aTurns) * vDen - mu * tMax * (vDen - vValid)

theorem reward_at_optimal (tMax lam mu vDen : Int) :
    rewardScaled 1 lam 0 tMax mu vDen vDen = tMax * vDen := by
  dsimp [rewardScaled]
  rw [Int.mul_zero, Int.sub_zero, Int.one_mul, Int.sub_self, Int.mul_zero, Int.sub_zero]

theorem reward_at_insufficient_zero_valid (lam aTurns tMax mu vDen : Int) :
    rewardScaled 0 lam aTurns tMax mu vDen 0 = -(mu * tMax * vDen) := by
  dsimp [rewardScaled]
  rw [Int.zero_mul, Int.zero_mul, Int.sub_zero, Int.zero_sub]

theorem reward_upper_bound_suf1 (lam aTurns tMax mu vDen vValid : Int)
    (hlam : 0 <= lam) (ha : 0 <= aTurns) (ht : 0 <= tMax)
    (hmu : 0 <= mu) (hvd : 0 <= vDen) (hv : vValid <= vDen) :
    rewardScaled 1 lam aTurns tMax mu vDen vValid <= tMax * vDen := by
  dsimp [rewardScaled]
  rw [Int.one_mul]
  have hla : 0 <= lam * aTurns := Int.mul_nonneg hlam ha
  have h1 : (tMax - lam * aTurns) * vDen <= tMax * vDen := by
    have hs : tMax - lam * aTurns <= tMax := by
      have hsub := Int.sub_le_sub_left hla tMax
      rw [Int.sub_zero] at hsub
      exact hsub
    exact Int.mul_le_mul_of_nonneg_right hs hvd
  have hpen : 0 <= mu * tMax * (vDen - vValid) :=
    Int.mul_nonneg (Int.mul_nonneg hmu ht) (Int.sub_nonneg.mpr hv)
  have h2 : (tMax - lam * aTurns) * vDen - mu * tMax * (vDen - vValid) <=
      (tMax - lam * aTurns) * vDen := by
    have hsub := Int.sub_le_sub_left hpen ((tMax - lam * aTurns) * vDen)
    rw [Int.sub_zero] at hsub
    exact hsub
  exact Int.le_trans h2 h1

theorem reward_upper_bound_suf0 (lam aTurns tMax mu vDen vValid : Int)
    (hmu : 0 <= mu) (ht : 0 <= tMax) (hv : vValid <= vDen) :
    rewardScaled 0 lam aTurns tMax mu vDen vValid <= 0 := by
  dsimp [rewardScaled]
  rw [Int.zero_mul, Int.zero_mul, Int.zero_sub]
  have hpen : 0 <= mu * tMax * (vDen - vValid) :=
    Int.mul_nonneg (Int.mul_nonneg hmu ht) (Int.sub_nonneg.mpr hv)
  have hn := Int.neg_le_neg hpen
  rw [Int.neg_zero] at hn
  exact hn

theorem reward_lower_bound_suf0 (lam aTurns tMax mu vDen vValid : Int)
    (hmu : 0 <= mu) (ht : 0 <= tMax) (hv0 : 0 <= vValid) :
    -(mu * tMax * vDen) <= rewardScaled 0 lam aTurns tMax mu vDen vValid := by
  dsimp [rewardScaled]
  rw [Int.zero_mul, Int.zero_mul, Int.zero_sub]
  have hvs : vDen - vValid <= vDen := by
    have hsub := Int.sub_le_sub_left hv0 vDen
    rw [Int.sub_zero] at hsub
    exact hsub
  have hm : mu * tMax * (vDen - vValid) <= mu * tMax * vDen :=
    Int.mul_le_mul_of_nonneg_left hvs (Int.mul_nonneg hmu ht)
  exact Int.neg_le_neg hm

theorem reward_monotone_in_validity (suf lam aTurns tMax mu vDen v1 v2 : Int)
    (hmu : 0 <= mu) (ht : 0 <= tMax) (hv : v1 <= v2) :
    rewardScaled suf lam aTurns tMax mu vDen v1 <=
      rewardScaled suf lam aTurns tMax mu vDen v2 := by
  dsimp [rewardScaled]
  have hs : vDen - v2 <= vDen - v1 := Int.sub_le_sub_left hv vDen
  have hm : mu * tMax * (vDen - v2) <= mu * tMax * (vDen - v1) :=
    Int.mul_le_mul_of_nonneg_left hs (Int.mul_nonneg hmu ht)
  exact Int.sub_le_sub_left hm _

theorem reward_antitone_in_turns_suf1 (lam a1 a2 tMax mu vDen vValid : Int)
    (hlam : 0 <= lam) (hvd : 0 <= vDen) (ha : a1 <= a2) :
    rewardScaled 1 lam a2 tMax mu vDen vValid <=
      rewardScaled 1 lam a1 tMax mu vDen vValid := by
  dsimp [rewardScaled]
  rw [Int.one_mul, Int.one_mul]
  have h1 : lam * a1 <= lam * a2 := Int.mul_le_mul_of_nonneg_left ha hlam
  have h2 : tMax - lam * a2 <= tMax - lam * a1 := Int.sub_le_sub_left h1 tMax
  have h3 : (tMax - lam * a2) * vDen <= (tMax - lam * a1) * vDen :=
    Int.mul_le_mul_of_nonneg_right h2 hvd
  exact Int.sub_le_sub_right h3 _

theorem turn_ratio_nonneg (a tMax : Int) (ha : 0 <= a) (ht : 0 <= tMax) :
    0 <= a * tMax :=
  Int.mul_nonneg ha ht

theorem validity_penalty_zero_when_valid (mu tMax vDen : Int) :
    mu * tMax * (vDen - vDen) = 0 := by
  rw [Int.sub_self, Int.mul_zero]

theorem sft_mask_zero_drops_term (loss : Int) :
    0 * loss = 0 :=
  Int.zero_mul loss

theorem sft_mask_one_keeps_term (loss : Int) :
    1 * loss = loss :=
  Int.one_mul loss

theorem mask_sum_nonneg (m1 m2 m3 : Int) (h1 : 0 <= m1) (h2 : 0 <= m2) (h3 : 0 <= m3) :
    0 <= m1 + m2 + m3 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem mask_sum_pos_of_active (m1 m2 : Int) (h1 : 0 < m1) (h2 : 0 <= m2) :
    0 < m1 + m2 :=
  Int.add_pos_of_pos_of_nonneg h1 h2

theorem grpo_adv_sign_flip (w adv : Int) :
    w * (-adv) = -(w * adv) :=
  Int.mul_neg w adv

theorem lam_budget_nonneg (tMax aTurns : Int) (h : aTurns <= tMax) :
    0 <= tMax - aTurns :=
  Int.sub_nonneg.mpr h

theorem concrete_reward_mid :
    (1 : Int) * (10 - 2) * 4 - 2 * 10 * (4 - 3) = 12 := by decide

theorem concrete_reward_fail :
    (0 : Int) * (10 - 2) * 4 - 2 * 10 * (4 - 0) = -80 := by decide

theorem suf_binary_nonneg (s : Int) (h : s = 0 ∨ s = 1) : 0 <= s := by
  cases h with
  | inl hz => rw [hz]; exact Int.le_refl 0
  | inr ho => rw [ho]; decide

theorem suf_binary_le_one (s : Int) (h : s = 0 ∨ s = 1) : s <= 1 := by
  cases h with
  | inl hz => rw [hz]; decide
  | inr ho => rw [ho]; exact Int.le_refl 1

theorem concrete_grpo_num_sample :
    (22 : Int) + 9 - 20 = 11 := by decide

end DiscourseInquiryRewardBounds
