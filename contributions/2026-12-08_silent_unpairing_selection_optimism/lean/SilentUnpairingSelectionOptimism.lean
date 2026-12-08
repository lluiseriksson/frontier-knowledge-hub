/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11286
  Du et al. — Silent Unpairing Selection Optimism & Paired Variance Bounds
  (20 theorems, Init-only).
-/

namespace SilentUnpairingSelectionOptimism

def optBias (eDj eMuj : Int) : Int := eDj - eMuj

def pairedVar (va vb cov : Int) : Int := va + vb - 2 * cov

def max2 (a b : Int) : Int := if a <= b then b else a

theorem max2_ge_left (a b : Int) : a <= max2 a b := by
  unfold max2
  split
  · next h => exact h
  · exact Int.le_refl a

theorem max2_ge_right (a b : Int) : b <= max2 a b := by
  unfold max2
  split
  · exact Int.le_refl b
  · next hn => exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem max2_comm (a b : Int) : max2 a b = max2 b a := by
  unfold max2
  split
  · next h1 =>
    split
    · next h2 => exact Int.le_antisymm h2 h1
    · rfl
  · next hn1 =>
    split
    · rfl
    · next hn2 => exact absurd (Int.le_of_lt (Int.lt_of_not_ge hn1)) hn2

theorem max2_idem (a : Int) : max2 a a = a := by
  unfold max2
  split
  · rfl
  · next hn => exact absurd (Int.le_refl a) hn

theorem max2_avg_dominates {d1a d2a d1b d2b mu1 mu2 : Int}
    (_hm1 : mu1 <= max2 mu1 mu2) (_hm2 : mu2 <= max2 mu1 mu2)
    (_hd1a : d1a <= max2 d1a d2a) (_hd1b : d1b <= max2 d1b d2b)
    (_hd2a : d2a <= max2 d1a d2a) (_hd2b : d2b <= max2 d1b d2b)
    (_eq1 : d1a + d1b = mu1 + mu1) (_eq2 : d2a + d2b = mu2 + mu2) :
    max2 mu1 mu2 + max2 mu1 mu2 <= max2 (mu1 + mu1) (mu2 + mu2) := by
  unfold max2
  split
  · next h =>
    have h2 : mu1 + mu1 <= mu2 + mu2 := Int.add_le_add h h
    split
    · exact Int.le_refl _
    · next hn => exact absurd h2 hn
  · next hn =>
    have h1 : mu2 + mu2 <= mu1 + mu1 := Int.add_le_add (Int.le_of_lt (Int.lt_of_not_ge hn)) (Int.le_of_lt (Int.lt_of_not_ge hn))
    split
    · next h => exact h
    · exact Int.le_refl _

theorem max2_pointwise_dom (d1a d2a d1b d2b : Int) :
    d1a + d1b <= max2 d1a d2a + max2 d1b d2b :=
  Int.add_le_add (max2_ge_left d1a d2a) (max2_ge_left d1b d2b)

theorem max2_pointwise_dom_right (d1a d2a d1b d2b : Int) :
    d2a + d2b <= max2 d1a d2a + max2 d1b d2b :=
  Int.add_le_add (max2_ge_right d1a d2a) (max2_ge_right d1b d2b)

theorem optBias_nonneg {eDj eMuj : Int} (h : eMuj <= eDj) : 0 <= optBias eDj eMuj :=
  Int.sub_nonneg_of_le h

theorem optBias_noop (mu : Int) : optBias mu mu = 0 := Int.sub_self mu

theorem optBias_ge_gap {maxMu eDj eMuj : Int} (h : maxMu <= eDj) :
    maxMu - eMuj <= optBias eDj eMuj := Int.sub_le_sub_right h eMuj

theorem pairedVar_uncorr (va vb : Int) : pairedVar va vb 0 = va + vb := by
  unfold pairedVar
  rw [Int.mul_zero, Int.sub_zero]

theorem pairedVar_pos_cov_reduces {va vb cov : Int} (h : 0 <= cov) :
    pairedVar va vb cov <= pairedVar va vb 0 := by
  unfold pairedVar
  rw [Int.mul_zero, Int.sub_zero]
  exact Int.sub_le_self (va + vb) (Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 2)) h)

theorem pairedVar_identical (v : Int) : pairedVar v v v = 0 := by
  unfold pairedVar
  rw [<- Int.two_mul v, Int.sub_self]

theorem pairedVar_anti_cov {va vb c1 c2 : Int} (hc : c1 <= c2) :
    pairedVar va vb c2 <= pairedVar va vb c1 :=
  Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_left hc (Int.le_of_lt (by decide : (0 : Int) < 2))) (va + vb)

theorem pairedVar_comm (va vb cov : Int) : pairedVar va vb cov = pairedVar vb va cov := by
  unfold pairedVar
  rw [Int.add_comm va vb]

theorem optBias_mono {d1 d2 m : Int} (h : d1 <= d2) : optBias d1 m <= optBias d2 m :=
  Int.sub_le_sub_right h m

theorem max2_sample : max2 3 7 = 7 := rfl

theorem optBias_sample : optBias 10 6 = 4 := rfl

theorem pairedVar_sample : pairedVar 5 5 2 = 6 := rfl

theorem pairedVar_zero_sample : pairedVar 7 7 7 = 0 := rfl

end SilentUnpairingSelectionOptimism
