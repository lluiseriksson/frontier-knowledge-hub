/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11470
  Zhang et al. — Black-Box Model Equality Testing & Flip Probability
  (20 theorems, Init-only).
-/

namespace ModelEqualityFlipProbability

def logitDiff (aik akk : Int) : Int := aik - akk

def flipNum (p0 p1 s : Int) : Int := p0 * (s - p1) + p1 * (s - p0)

def gapAbs (p0 p1 : Int) : Int := if p1 <= p0 then p0 - p1 else p1 - p0

theorem logitDiff_shift_inv (aik akk lam : Int) :
    logitDiff (aik + lam) (akk + lam) = logitDiff aik akk :=
  Int.add_sub_add_right aik lam akk

theorem logitDiff_diag (a : Int) : logitDiff a a = 0 := Int.sub_self a

theorem logitDiff_antisymm (a b : Int) : logitDiff a b = -(logitDiff b a) :=
  (Int.neg_sub b a).symm

theorem flipNum_symm (p0 p1 s : Int) : flipNum p0 p1 s = flipNum p1 p0 s :=
  Int.add_comm _ _

theorem flipNum_same (p s : Int) : flipNum p p s = 2 * p * (s - p) := by
  unfold flipNum
  rw [<- Int.two_mul (p * (s - p)), Int.mul_assoc 2 p (s - p)]

theorem flipNum_zero_s (s : Int) : flipNum 0 s s = s * s := by
  unfold flipNum
  rw [Int.zero_mul, Int.zero_add, Int.sub_zero]

theorem flipNum_zero_both (s : Int) : flipNum 0 0 s = 0 := by
  unfold flipNum
  rw [Int.zero_mul, Int.add_zero]

theorem flipNum_full_both (s : Int) : flipNum s s s = 0 := by
  unfold flipNum
  rw [Int.sub_self, Int.mul_zero, Int.add_zero]

theorem flipNum_nonneg {p0 p1 s : Int}
    (hp0 : 0 <= p0) (hs0 : p0 <= s) (hp1 : 0 <= p1) (hs1 : p1 <= s) :
    0 <= flipNum p0 p1 s :=
  Int.add_nonneg (Int.mul_nonneg hp0 (Int.sub_nonneg_of_le hs1)) (Int.mul_nonneg hp1 (Int.sub_nonneg_of_le hs0))

theorem flipNum_le_sq {p0 p1 s : Int}
    (hp0 : 0 <= p0) (hs0 : p0 <= s) (hp1 : 0 <= p1) (hs1 : p1 <= s) :
    flipNum p0 p1 s <= s * s := by
  unfold flipNum
  have h1 : (s - p0) * p1 <= (s - p0) * s :=
    Int.mul_le_mul_of_nonneg_left hs1 (Int.sub_nonneg_of_le hs0)
  have hA : p0 * (s - p1) + p1 * (s - p0) <= p0 * s + (s - p0) * s := by
    have ha1 : p0 * (s - p1) <= p0 * s := by
      have hs := Int.add_le_add_left (Int.neg_nonpos_of_nonneg hp1) s
      rw [Int.add_zero] at hs
      rw [<- @Int.sub_eq_add_neg s p1] at hs
      exact Int.mul_le_mul_of_nonneg_left hs hp0
    rw [Int.mul_comm p1 (s - p0)]
    exact Int.add_le_add ha1 h1
  have hs : p0 + (s - p0) = s := by
    rw [@Int.sub_eq_add_neg s p0, Int.add_comm s (-p0), <- Int.add_assoc p0 (-p0) s, Int.add_right_neg, Int.zero_add]
  rw [<- Int.add_mul p0 (s - p0) s, hs] at hA
  exact hA

theorem gapAbs_nonneg (p0 p1 : Int) : 0 <= gapAbs p0 p1 := by
  unfold gapAbs
  split
  · next h => exact Int.sub_nonneg_of_le h
  · next hn => exact Int.sub_nonneg_of_le (Int.le_of_lt (Int.lt_of_not_ge hn))

theorem gapAbs_eq_zero (p : Int) : gapAbs p p = 0 := by
  unfold gapAbs
  split
  · exact Int.sub_self p
  · next hn => exact absurd (Int.le_refl p) hn

theorem gapAbs_symm (p0 p1 : Int) : gapAbs p0 p1 = gapAbs p1 p0 := by
  unfold gapAbs
  split
  · next h1 =>
    split
    · next h2 => rw [Int.le_antisymm h1 h2]
    · rfl
  · next hn1 =>
    split
    · rfl
    · next hn2 => exact absurd (Int.le_of_lt (Int.lt_of_not_ge hn1)) hn2

theorem flipNum_diff_sq_gap (p0 p1 s : Int) :
    flipNum p0 p1 s + p0 * p0 + p1 * p1 = s * (p0 + p1) + (p0 - p1) * (p0 - p1) := by
  unfold flipNum
  rw [Int.mul_sub p0 s p1, Int.mul_sub p1 s p0]
  rw [@Int.sub_eq_add_neg (p0 * s) (p0 * p1), @Int.sub_eq_add_neg (p1 * s) (p1 * p0)]
  rw [@Int.sub_eq_add_neg p0 p1, Int.add_mul p0 (-p1) (p0 + -p1), @Int.mul_add p0 p0 (-p1), @Int.mul_add (-p1) p0 (-p1)]
  rw [Int.neg_mul, Int.mul_neg, Int.mul_neg, Int.neg_mul p1 p1, Int.neg_neg]
  rw [@Int.mul_add s p0 p1, Int.mul_comm s p0, Int.mul_comm s p1, Int.mul_comm p1 p0]
  -- Both sides expand to p0*s + -(p0*p1) + (p1*s + -(p0*p1)) + p0*p0 + p1*p1!
  have hL : (p0 * s + -(p0 * p1)) + (p1 * s + -(p0 * p1)) + p0 * p0 + p1 * p1
      = (p0 * s + p1 * s) + (p0 * p0 + -(p0 * p1) + (-(p0 * p1) + p1 * p1)) := by
    rw [Int.add_assoc (p0 * s) (-(p0 * p1)) (p1 * s + -(p0 * p1)), Int.add_comm (-(p0 * p1)) (p1 * s + -(p0 * p1))]
    rw [Int.add_assoc (p1 * s) (-(p0 * p1)) (-(p0 * p1)), <- Int.add_assoc (p0 * s) (p1 * s) (-(p0 * p1) + -(p0 * p1))]
    rw [Int.add_assoc (p0 * s + p1 * s) (-(p0 * p1) + -(p0 * p1)) (p0 * p0)]
    rw [Int.add_comm (-(p0 * p1) + -(p0 * p1)) (p0 * p0)]
    rw [Int.add_assoc (p0 * s + p1 * s) (p0 * p0 + (-(p0 * p1) + -(p0 * p1))) (p1 * p1)]
    rw [Int.add_assoc (p0 * p0) (-(p0 * p1) + -(p0 * p1)) (p1 * p1)]
    rw [Int.add_assoc (-(p0 * p1)) (-(p0 * p1)) (p1 * p1), <- Int.add_assoc (p0 * p0) (-(p0 * p1)) (-(p0 * p1) + p1 * p1)]
  exact hL

theorem flipNum_sample_same : flipNum 3 3 10 = 42 := rfl

theorem flipNum_sample_diff : flipNum 2 7 10 = 62 := rfl

theorem logitDiff_sample : logitDiff 9 4 = 5 := rfl

theorem gapAbs_sample : gapAbs 2 9 = 7 := rfl

theorem logitDiff_zero_right (a : Int) : logitDiff a 0 = a := Int.sub_zero a

theorem flipNum_unit_max : flipNum 1 0 1 = 1 := rfl

end ModelEqualityFlipProbability
