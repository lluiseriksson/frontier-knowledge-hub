/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11585
  Tsai et al. — Mobile 3-D Facial Phenotyping & Repeat-Anchored Bias Correction
  (20 theorems, Init-only).
-/

namespace NuisanceRegressionBiasCorrection

def correct1 (tz tq q0 b : Int) : Int := tz - (tq - q0) * b

def correct2 (tz q1 q01 b1 q2 q02 b2 : Int) : Int :=
  tz - ((q1 - q01) * b1 + (q2 - q02) * b2)

def absErr (a b : Int) : Int := if b <= a then a - b else b - a

theorem correct1_at_ref (tz q0 b : Int) : correct1 tz q0 q0 b = tz := by
  unfold correct1
  rw [Int.sub_self, Int.zero_mul, Int.sub_zero]

theorem correct1_zero_beta (tz tq q0 : Int) : correct1 tz tq q0 0 = tz := by
  unfold correct1
  rw [Int.mul_zero, Int.sub_zero]

theorem correct1_zero_tz (q0 b : Int) : correct1 0 q0 q0 b = 0 :=
  correct1_at_ref 0 q0 b

theorem correct1_shift_tz (tz dt tq q0 b : Int) :
    correct1 (tz + dt) tq q0 b = correct1 tz tq q0 b + dt := by
  unfold correct1
  rw [@Int.sub_eq_add_neg (tz + dt) _, @Int.sub_eq_add_neg tz _, Int.add_assoc, Int.add_comm dt _,
      <- Int.add_assoc]

theorem correct1_neg_beta (tz tq q0 b : Int) :
    correct1 tz tq q0 (-b) = tz + (tq - q0) * b := by
  unfold correct1
  rw [Int.mul_neg, Int.sub_neg]

theorem correct1_swap_ref (tz tq q0 b : Int) :
    correct1 tz q0 tq b = tz + (tq - q0) * b := by
  unfold correct1
  rw [<- Int.neg_sub tq q0, Int.neg_mul, Int.sub_neg]

theorem correct1_sum_zero (tz tq q0 b : Int) :
    correct1 tz tq q0 b + correct1 tz q0 tq b = tz + tz := by
  unfold correct1
  rw [<- Int.neg_sub tq q0, Int.neg_mul, Int.sub_neg]
  rw [@Int.sub_eq_add_neg tz _]
  rw [Int.add_assoc tz _ (tz + (tq - q0) * b)]
  rw [Int.add_comm (-((tq - q0) * b)) (tz + (tq - q0) * b)]
  rw [Int.add_assoc tz ((tq - q0) * b) (-((tq - q0) * b)), Int.add_right_neg, Int.add_zero]

theorem correct1_nuisance_invariant (tz tq q0 b delta : Int) :
    correct1 (tz + delta * b) (tq + delta) q0 b = correct1 tz tq q0 b := by
  unfold correct1
  have hd : tq + delta - q0 = (tq - q0) + delta := by
    rw [@Int.sub_eq_add_neg (tq + delta) q0, @Int.sub_eq_add_neg tq q0, Int.add_assoc, Int.add_comm delta (-q0), <- Int.add_assoc]
  rw [hd, Int.add_mul]
  rw [@Int.sub_eq_add_neg (tz + delta * b) _, @Int.sub_eq_add_neg tz _, Int.neg_add]
  rw [Int.add_assoc tz (delta * b) _]
  rw [Int.add_comm (-((tq - q0) * b)) (-(delta * b)), <- Int.add_assoc (delta * b) (-(delta * b)) _]
  rw [Int.add_right_neg, Int.zero_add]

theorem correct1_mono_tz {z1 z2 tq q0 b : Int} (h : z1 <= z2) :
    correct1 z1 tq q0 b <= correct1 z2 tq q0 b := by
  unfold correct1
  exact Int.sub_le_sub_right h ((tq - q0) * b)

theorem correct2_at_ref (tz q01 b1 q02 b2 : Int) :
    correct2 tz q01 q01 b1 q02 q02 b2 = tz := by
  unfold correct2
  rw [Int.sub_self, Int.sub_self, Int.zero_mul, Int.zero_mul, Int.add_zero, Int.sub_zero]

theorem correct2_zero_beta (tz q1 q01 q2 q02 : Int) :
    correct2 tz q1 q01 0 q2 q02 0 = tz := by
  unfold correct2
  rw [Int.mul_zero, Int.mul_zero, Int.add_zero, Int.sub_zero]

theorem correct2_reduce_second (tz q1 q01 b1 q02 b2 : Int) :
    correct2 tz q1 q01 b1 q02 q02 b2 = correct1 tz q1 q01 b1 := by
  unfold correct2 correct1
  rw [Int.sub_self, Int.zero_mul, Int.add_zero]

theorem correct2_reduce_first (tz q01 b1 q2 q02 b2 : Int) :
    correct2 tz q01 q01 b1 q2 q02 b2 = correct1 tz q2 q02 b2 := by
  unfold correct2 correct1
  rw [Int.sub_self, Int.zero_mul, Int.zero_add]

theorem correct2_comm_terms (tz q1 q01 b1 q2 q02 b2 : Int) :
    correct2 tz q1 q01 b1 q2 q02 b2 = correct2 tz q2 q02 b2 q1 q01 b1 := by
  unfold correct2
  rw [Int.add_comm ((q1 - q01) * b1) ((q2 - q02) * b2)]

theorem absErr_self (a : Int) : absErr a a = 0 := by
  unfold absErr
  split
  · exact Int.sub_self a
  · next h => exact absurd (Int.le_refl a) h

theorem absErr_nonneg (a b : Int) : 0 <= absErr a b := by
  unfold absErr
  split
  · next h => exact Int.sub_nonneg_of_le h
  · next h =>
    have hlt : a < b := Int.lt_of_not_ge h
    exact Int.sub_nonneg_of_le (Int.le_of_lt hlt)

theorem absErr_symm (a b : Int) : absErr a b = absErr b a := by
  unfold absErr
  split
  · next hba =>
    split
    · next hab =>
      have eqab : a = b := Int.le_antisymm hab hba
      rw [eqab]
    · rfl
  · next hnba =>
    split
    · rfl
    · next hnab =>
      have hab : a <= b := Int.le_of_lt (Int.lt_of_not_ge hnba)
      exact absurd hab hnab

theorem absErr_zero_iff_eq (a b : Int) (h : absErr a b = 0) : a = b := by
  unfold absErr at h
  split at h
  · next hle =>
    have h2 : a <= b := Int.le_of_sub_nonpos (Int.le_of_eq h)
    exact Int.le_antisymm h2 hle
  · next hnot =>
    have h2 : b <= a := Int.le_of_sub_nonpos (Int.le_of_eq h)
    exact absurd h2 hnot

theorem absErr_unit_sample : absErr 7 3 = 4 := rfl

theorem correct1_unit_sample : correct1 10 5 2 3 = 1 := rfl

end NuisanceRegressionBiasCorrection
