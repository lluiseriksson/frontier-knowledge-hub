/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11279
  Cedeño, Gross, Carvajal, Agüero & González — Gaussian Mixture Merge Variance Excess
  (20 theorems, Init-only).
-/

namespace RunnallsGaussianMergeMoments

def sq (x : Int) : Int := x * x

def mergedMeanNum (w1 m1 w2 m2 : Int) : Int := w1 * m1 + w2 * m2

def excessVarScaled (w1 w2 m1 m2 : Int) : Int := w1 * w2 * sq (m1 - m2)

def mergedVarScaled (w1 w2 p1 p2 m1 m2 : Int) : Int :=
  (w1 + w2) * (w1 * p1 + w2 * p2) + excessVarScaled w1 w2 m1 m2

theorem sq_nonneg (x : Int) : 0 <= sq x := by
  unfold sq
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have h2 : 0 <= -x := Int.neg_nonneg_of_nonpos h
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg h2 h2

theorem sq_neg (x : Int) : sq (-x) = sq x := Int.neg_mul_neg x x

theorem sq_zero : sq 0 = 0 := rfl

theorem excessVarScaled_nonneg {w1 w2 : Int} (h1 : 0 <= w1) (h2 : 0 <= w2) (m1 m2 : Int) :
    0 <= excessVarScaled w1 w2 m1 m2 :=
  Int.mul_nonneg (Int.mul_nonneg h1 h2) (sq_nonneg (m1 - m2))

theorem excessVarScaled_equal_means (w1 w2 m : Int) : excessVarScaled w1 w2 m m = 0 := by
  unfold excessVarScaled
  rw [Int.sub_self, sq_zero, Int.mul_zero]

theorem excessVarScaled_symm (w1 w2 m1 m2 : Int) :
    excessVarScaled w1 w2 m1 m2 = excessVarScaled w2 w1 m2 m1 := by
  unfold excessVarScaled
  rw [Int.mul_comm w1 w2, <- Int.neg_sub m2 m1, sq_neg]

theorem excessVarScaled_shift (w1 w2 m1 m2 c : Int) :
    excessVarScaled w1 w2 (m1 + c) (m2 + c) = excessVarScaled w1 w2 m1 m2 := by
  unfold excessVarScaled
  rw [Int.add_sub_add_right]

theorem excessVarScaled_zero_left (w2 m1 m2 : Int) : excessVarScaled 0 w2 m1 m2 = 0 := by
  unfold excessVarScaled
  rw [Int.zero_mul, Int.zero_mul]

theorem excessVarScaled_zero_right (w1 m1 m2 : Int) : excessVarScaled w1 0 m1 m2 = 0 := by
  unfold excessVarScaled
  rw [Int.mul_zero, Int.zero_mul]

theorem mergedMeanNum_symm (w1 m1 w2 m2 : Int) :
    mergedMeanNum w1 m1 w2 m2 = mergedMeanNum w2 m2 w1 m1 :=
  Int.add_comm (w1 * m1) (w2 * m2)

theorem mergedMeanNum_same_mean (w1 w2 m : Int) :
    mergedMeanNum w1 m w2 m = (w1 + w2) * m := by
  unfold mergedMeanNum
  rw [<- Int.add_mul]

theorem mergedMeanNum_shift (w1 m1 w2 m2 c : Int) :
    mergedMeanNum w1 (m1 + c) w2 (m2 + c) = mergedMeanNum w1 m1 w2 m2 + (w1 + w2) * c := by
  unfold mergedMeanNum
  rw [Int.mul_add w1 m1 c, Int.mul_add w2 m2 c, Int.add_mul w1 w2 c]
  rw [Int.add_assoc (w1 * m1) (w1 * c) (w2 * m2 + w2 * c)]
  rw [Int.add_comm (w1 * c) (w2 * m2 + w2 * c), Int.add_assoc (w2 * m2) (w2 * c) (w1 * c)]
  rw [Int.add_comm (w2 * c) (w1 * c), <- Int.add_assoc (w1 * m1) (w2 * m2) (w1 * c + w2 * c)]

theorem mergedVarScaled_symm (w1 w2 p1 p2 m1 m2 : Int) :
    mergedVarScaled w1 w2 p1 p2 m1 m2 = mergedVarScaled w2 w1 p2 p1 m2 m1 := by
  unfold mergedVarScaled
  rw [Int.add_comm w1 w2, Int.add_comm (w1 * p1) (w2 * p2), excessVarScaled_symm]

theorem mergedVarScaled_shift (w1 w2 p1 p2 m1 m2 c : Int) :
    mergedVarScaled w1 w2 p1 p2 (m1 + c) (m2 + c) = mergedVarScaled w1 w2 p1 p2 m1 m2 := by
  unfold mergedVarScaled
  rw [excessVarScaled_shift]

theorem mergedVarScaled_nonneg {w1 w2 p1 p2 : Int}
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (hp1 : 0 <= p1) (hp2 : 0 <= p2) (m1 m2 : Int) :
    0 <= mergedVarScaled w1 w2 p1 p2 m1 m2 :=
  Int.add_nonneg
    (Int.mul_nonneg (Int.add_nonneg hw1 hw2) (Int.add_nonneg (Int.mul_nonneg hw1 hp1) (Int.mul_nonneg hw2 hp2)))
    (excessVarScaled_nonneg hw1 hw2 m1 m2)

theorem mergedVarScaled_ge_mix {w1 w2 : Int} (hw1 : 0 <= w1) (hw2 : 0 <= w2) (p1 p2 m1 m2 : Int) :
    (w1 + w2) * (w1 * p1 + w2 * p2) <= mergedVarScaled w1 w2 p1 p2 m1 m2 :=
  Int.le_add_of_nonneg_right (excessVarScaled_nonneg hw1 hw2 m1 m2)

theorem mergedVarScaled_equal_means (w1 w2 p1 p2 m : Int) :
    mergedVarScaled w1 w2 p1 p2 m m = (w1 + w2) * (w1 * p1 + w2 * p2) := by
  unfold mergedVarScaled
  rw [excessVarScaled_equal_means, Int.add_zero]

theorem mergedVarScaled_mono_p1 {w1 w2 p1a p1b p2 m1 m2 : Int}
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (hp : p1a <= p1b) :
    mergedVarScaled w1 w2 p1a p2 m1 m2 <= mergedVarScaled w1 w2 p1b p2 m1 m2 :=
  Int.add_le_add_right
    (Int.mul_le_mul_of_nonneg_left (Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hp hw1) (w2 * p2)) (Int.add_nonneg hw1 hw2))
    (excessVarScaled w1 w2 m1 m2)

theorem mergedVarScaled_sample : mergedVarScaled 1 2 3 5 2 (-1) = 57 := rfl

theorem mergedMeanNum_sample : mergedMeanNum 1 2 2 (-1) = 0 := rfl

end RunnallsGaussianMergeMoments
