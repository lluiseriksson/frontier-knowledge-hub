/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11646
  Jinyuan Zhang — Outcome-Gated Reread Credit for Grounded RLVR
  (20 theorems, Init-only).
-/

namespace OutcomeGatedRereadRlvrCredit

def wScaled2 (scale p1 p2 : Int) : Int :=
  2 * scale + p1 - p2

def sumWeights2 (scale p1 p2 : Int) : Int :=
  wScaled2 scale p1 p2 + wScaled2 scale p2 p1

theorem sumWeights2_conservation (scale p1 p2 : Int) :
    sumWeights2 scale p1 p2 = 4 * scale := by
  unfold sumWeights2 wScaled2
  rw [@Int.sub_eq_add_neg (2 * scale + p1) p2, @Int.sub_eq_add_neg (2 * scale + p2) p1]
  rw [Int.add_assoc (2 * scale) p1 (-p2), Int.add_assoc (2 * scale) p2 (-p1)]
  rw [Int.add_assoc (2 * scale) (p1 + -p2) (2 * scale + (p2 + -p1))]
  rw [Int.add_comm (p1 + -p2) (2 * scale + (p2 + -p1))]
  rw [Int.add_assoc (2 * scale) (p2 + -p1) (p1 + -p2)]
  have hzero : (p2 + -p1) + (p1 + -p2) = 0 := by
    rw [Int.add_assoc p2 (-p1) (p1 + -p2), <- Int.add_assoc (-p1) p1 (-p2)]
    rw [Int.add_left_neg, Int.zero_add, Int.add_right_neg]
  rw [hzero, Int.add_zero, <- Int.two_mul (2 * scale), <- Int.mul_assoc 2 2 scale]
  rfl

theorem wScaled2_uniform (scale p : Int) :
    wScaled2 scale p p = 2 * scale := by
  unfold wScaled2
  rw [@Int.sub_eq_add_neg (2 * scale + p) p, Int.add_assoc (2 * scale) p (-p)]
  rw [Int.add_right_neg, Int.add_zero]

theorem wScaled2_nonneg {scale p1 p2 : Int}
    (hp1 : 0 <= p1) (hp2 : p2 <= scale) (hs : 0 <= scale) :
    0 <= wScaled2 scale p1 p2 := by
  unfold wScaled2
  have h1 : scale <= 2 * scale := by
    rw [Int.two_mul scale]
    have h := Int.add_le_add_right hs scale
    rw [Int.zero_add] at h
    exact h
  have h2 : p2 <= 2 * scale + p1 := by
    have ha : 2 * scale <= 2 * scale + p1 := by
      have h := Int.add_le_add_left hp1 (2 * scale)
      rw [Int.add_zero] at h
      exact h
    exact Int.le_trans (Int.le_trans hp2 h1) ha
  exact Int.sub_nonneg_of_le h2

theorem wScaled2_le_four_scale {scale p1 p2 : Int}
    (hp1 : p1 <= scale) (hp2 : 0 <= p2) (hs : 0 <= scale) :
    wScaled2 scale p1 p2 <= 4 * scale := by
  unfold wScaled2
  have ha : 2 * scale + p1 <= 3 * scale := by
    have h := Int.add_le_add_left hp1 (2 * scale)
    have h3 : 2 * scale + scale = 3 * scale := by
      have hm : (3 : Int) = 2 + 1 := rfl
      rw [hm, Int.add_mul 2 1 scale, Int.one_mul]
    rw [h3] at h
    exact h
  have hb : 3 * scale - p2 <= 3 * scale := by
    rw [@Int.sub_eq_add_neg (3 * scale) p2]
    have h := Int.add_le_add_left (Int.neg_nonpos_of_nonneg hp2) (3 * scale)
    rw [Int.add_zero] at h
    exact h
  have hc : 3 * scale <= 4 * scale := by
    have h4 : (4 : Int) = 3 + 1 := rfl
    rw [h4, Int.add_mul 3 1 scale, Int.one_mul]
    have h := Int.add_le_add_left hs (3 * scale)
    rw [Int.add_zero] at h
    exact h
  exact Int.le_trans (Int.sub_le_sub_right ha p2) (Int.le_trans hb hc)

theorem wScaled2_mono_p1 {scale p1a p1b p2 : Int} (h : p1a <= p1b) :
    wScaled2 scale p1a p2 <= wScaled2 scale p1b p2 :=
  Int.sub_le_sub_right (Int.add_le_add_left h (2 * scale)) p2

theorem wScaled2_anti_p2 {scale p1 p2a p2b : Int} (h : p2a <= p2b) :
    wScaled2 scale p1 p2b <= wScaled2 scale p1 p2a :=
  Int.sub_le_sub_left h (2 * scale + p1)

theorem dirGap_eq_diff (s p1 p2 : Int) :
    (wScaled2 s p1 p2 - 2 * s) = p1 - p2 := by
  unfold wScaled2
  rw [@Int.sub_eq_add_neg (2 * s + p1) p2, @Int.sub_eq_add_neg (2 * s + p1 + -p2) (2 * s)]
  rw [Int.add_comm (2 * s) p1, Int.add_assoc p1 (2 * s) (-p2), Int.add_assoc p1 (2 * s + -p2) (-(2 * s))]
  rw [Int.add_comm (2 * s) (-p2), Int.add_assoc (-p2) (2 * s) (-(2 * s))]
  rw [Int.add_right_neg, Int.add_zero]
  exact (@Int.sub_eq_add_neg p1 p2).symm

theorem dirGap_antisymm (s p1 p2 : Int) :
    (wScaled2 s p1 p2 - 2 * s) + (wScaled2 s p2 p1 - 2 * s) = 0 := by
  rw [dirGap_eq_diff, dirGap_eq_diff]
  rw [@Int.sub_eq_add_neg p1 p2, @Int.sub_eq_add_neg p2 p1]
  rw [Int.add_assoc p1 (-p2) (p2 + -p1), <- Int.add_assoc (-p2) p2 (-p1)]
  rw [Int.add_left_neg, Int.zero_add, Int.add_right_neg]

theorem sym_credit_weight_unit (p : Int) : 1 - (p - p) = 1 := by
  rw [Int.sub_self, Int.sub_zero]

theorem outcome_asymmetric_zero_alpha (d : Int) : 0 * (1 - 0) * d = 0 := by
  rw [Int.zero_mul, Int.zero_mul]

theorem outcome_asymmetric_full_alpha (s d : Int) : s * (s - s) * d = 0 := by
  rw [Int.sub_self, Int.mul_zero, Int.zero_mul]

theorem alpha_comp_nonneg {a tot : Int} (ha : 0 <= a) (ht : a <= tot) :
    0 <= a * (tot - a) :=
  Int.mul_nonneg ha (Int.sub_nonneg_of_le ht)

theorem alpha_comp_symm (a tot : Int) :
    a * (tot - a) = (tot - (tot - a)) * (tot - a) := by
  have hid : tot - (tot - a) = a := by
    rw [@Int.sub_eq_add_neg tot (tot - a), @Int.sub_eq_add_neg tot a, Int.neg_add, Int.neg_neg]
    rw [<- Int.add_assoc tot (-tot) a, Int.add_right_neg, Int.zero_add]
  rw [hid]

theorem loo_weight_identity (t1 w : Int) :
    t1 * 1 - w + w = t1 := by
  rw [Int.mul_one, Int.sub_add_cancel]

theorem loo_weight_zero_t (w : Int) : (1 : Int) - w + w = 1 := Int.sub_add_cancel 1 w

theorem wScaled2_zero_scale : wScaled2 0 1 1 = 0 := rfl

theorem wScaled2_sample : wScaled2 10 8 4 = 24 := rfl

theorem sumWeights2_sample : sumWeights2 10 8 4 = 40 := rfl

theorem dirGap_sample : wScaled2 10 8 4 - 20 = 4 := rfl

theorem alpha_comp_sample : (3 : Int) * (10 - 3) = 21 := rfl

end OutcomeGatedRereadRlvrCredit
