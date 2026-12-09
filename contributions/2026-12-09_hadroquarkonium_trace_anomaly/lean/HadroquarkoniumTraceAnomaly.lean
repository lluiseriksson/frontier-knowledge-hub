/-
  arXiv:2612.10863 — Hadroquarkonium Chromoelectric Anomaly Split & Sum-Rule Attraction
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace HadroquarkoniumTraceAnomaly

def fieldDiag2 (eSq bSq : Int) : Int := eSq - bSq

def stressT002 (eSq bSq : Int) : Int := eSq + bSq

def sumRuleScale (nuMh sigmaH : Int) : Int := nuMh - sigmaH

def effPotInt (alpha kRatio nuMh sigmaH : Int) : Int :=
  -(alpha * kRatio * (nuMh - sigmaH))

theorem hq_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem chromo_eSq_split (eSq bSq : Int) :
    fieldDiag2 eSq bSq + stressT002 eSq bSq = 2 * eSq := by
  unfold fieldDiag2 stressT002
  rw [@Int.sub_eq_add_neg eSq bSq, Int.add_assoc eSq (-bSq) (eSq + bSq)]
  rw [Int.add_comm (-bSq) (eSq + bSq), Int.add_assoc eSq bSq (-bSq)]
  rw [Int.add_right_neg, Int.add_zero, <- Int.two_mul eSq]

theorem chromo_bSq_split (eSq bSq : Int) :
    stressT002 eSq bSq - fieldDiag2 eSq bSq = 2 * bSq := by
  unfold stressT002 fieldDiag2
  rw [@Int.sub_eq_add_neg (eSq + bSq) (eSq - bSq), @Int.sub_eq_add_neg eSq bSq, @Int.neg_add eSq (-bSq), Int.neg_neg]
  rw [Int.add_assoc eSq bSq (-eSq + bSq), Int.add_comm bSq (-eSq + bSq)]
  rw [Int.add_assoc (-eSq) bSq bSq, <- Int.two_mul bSq, <- Int.add_assoc eSq (-eSq) (2 * bSq)]
  rw [Int.add_right_neg, Int.zero_add]

theorem stressT002_nonneg {eSq bSq : Int} (he : 0 <= eSq) (hb : 0 <= bSq) :
    0 <= stressT002 eSq bSq :=
  Int.add_nonneg he hb

theorem fieldDiag2_le_stress {eSq bSq : Int} (hb : 0 <= bSq) :
    fieldDiag2 eSq bSq <= stressT002 eSq bSq := by
  unfold fieldDiag2 stressT002
  exact Int.add_le_add_left (Int.le_trans (Int.neg_nonpos_of_nonneg hb) hb) eSq

theorem fieldDiag2_le_2eSq {eSq bSq : Int} (he : 0 <= eSq) (hb : 0 <= bSq) :
    fieldDiag2 eSq bSq <= 2 * eSq := by
  rw [<- chromo_eSq_split eSq bSq]
  have h := Int.add_le_add_left (stressT002_nonneg he hb) (fieldDiag2 eSq bSq)
  rw [Int.add_zero] at h
  exact h

theorem stressT002_self_dual (eSq : Int) : stressT002 eSq eSq = 2 * eSq := by
  unfold stressT002
  rw [<- Int.two_mul eSq]

theorem fieldDiag2_self_dual (eSq : Int) : fieldDiag2 eSq eSq = 0 := Int.sub_self eSq

theorem sumRuleScale_nonneg {nuMh sigmaH : Int} (h : sigmaH <= nuMh) :
    0 <= sumRuleScale nuMh sigmaH :=
  Int.sub_nonneg_of_le h

theorem sumRuleScale_pos {nuMh sigmaH : Int} (h : sigmaH < nuMh) :
    0 < sumRuleScale nuMh sigmaH :=
  Int.sub_pos.mpr h

theorem sumRuleScale_mono_mass {m1 m2 sigmaH : Int} (hm : m1 <= m2) :
    sumRuleScale m1 sigmaH <= sumRuleScale m2 sigmaH :=
  Int.sub_le_sub_right hm sigmaH

theorem sumRuleScale_anti_sigma {nuMh s1 s2 : Int} (hs : s1 <= s2) :
    sumRuleScale nuMh s2 <= sumRuleScale nuMh s1 := by
  unfold sumRuleScale
  rw [@Int.sub_eq_add_neg nuMh s2, @Int.sub_eq_add_neg nuMh s1]
  exact Int.add_le_add_left (Int.neg_le_neg hs) nuMh

theorem effPotInt_attractive {alpha kRatio nuMh sigmaH : Int}
    (ha : 0 <= alpha) (hk : 0 <= kRatio) (hs : sigmaH <= nuMh) :
    effPotInt alpha kRatio nuMh sigmaH <= 0 := by
  unfold effPotInt
  exact Int.neg_nonpos_of_nonneg (Int.mul_nonneg (Int.mul_nonneg ha hk) (Int.sub_nonneg_of_le hs))

theorem effPotInt_strict_bound {alpha kRatio nuMh sigmaH : Int}
    (ha : 0 < alpha) (hk : 0 < kRatio) (hs : sigmaH < nuMh) :
    effPotInt alpha kRatio nuMh sigmaH < 0 := by
  unfold effPotInt
  have hp := Int.mul_pos (Int.mul_pos ha hk) (Int.sub_pos.mpr hs)
  have hadd := Int.add_lt_add_left hp (-(alpha * kRatio * (nuMh - sigmaH)))
  rw [Int.add_zero, Int.add_left_neg] at hadd
  exact hadd

theorem effPotInt_zero_alpha (kRatio nuMh sigmaH : Int) :
    effPotInt 0 kRatio nuMh sigmaH = 0 := by
  unfold effPotInt
  rw [Int.zero_mul, Int.zero_mul, Int.neg_zero]

theorem effPotInt_zero_gap (alpha kRatio m : Int) :
    effPotInt alpha kRatio m m = 0 := by
  unfold effPotInt
  rw [Int.sub_self, Int.mul_zero, Int.neg_zero]

theorem effPotInt_anti_alpha {a1 a2 kRatio nuMh sigmaH : Int}
    (hk : 0 <= kRatio) (hs : sigmaH <= nuMh) (ha : a1 <= a2) :
    effPotInt a2 kRatio nuMh sigmaH <= effPotInt a1 kRatio nuMh sigmaH := by
  unfold effPotInt
  apply Int.neg_le_neg
  exact Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_right ha hk) (Int.sub_nonneg_of_le hs)

theorem effPotInt_anti_sigma_drop {alpha kRatio nuMh s1 s2 : Int}
    (ha : 0 <= alpha) (hk : 0 <= kRatio) (hs : s1 <= s2) :
    effPotInt alpha kRatio nuMh s1 <= effPotInt alpha kRatio nuMh s2 := by
  unfold effPotInt
  apply Int.neg_le_neg
  exact Int.mul_le_mul_of_nonneg_left (sumRuleScale_anti_sigma hs) (Int.mul_nonneg ha hk)

theorem effPotInt_scale_alpha (c alpha kRatio nuMh sigmaH : Int) :
    effPotInt (c * alpha) kRatio nuMh sigmaH = c * effPotInt alpha kRatio nuMh sigmaH := by
  unfold effPotInt
  rw [Int.mul_assoc c alpha kRatio, Int.mul_assoc c (alpha * kRatio) (nuMh - sigmaH), Int.mul_neg]

theorem chromo_energy_difference_sum (eSq bSq : Int) :
    (eSq - bSq) + (eSq + bSq) = 2 * eSq :=
  chromo_eSq_split eSq bSq

end HadroquarkoniumTraceAnomaly
