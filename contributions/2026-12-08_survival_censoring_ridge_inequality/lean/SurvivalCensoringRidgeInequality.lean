/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11229
  Hoshino, Otsu & Toyabe — Survival Cohort Decomposition & Ridge PSD Bound
  (20 theorems, Init-only).
-/

namespace SurvivalCensoringRidgeInequality

def recNeg (_scale w2 r2 w4 r4 : Int) : Int := w2 * r2 + w4 * r4

def unrecNeg (scale w2 r2 w4 r4 : Int) : Int :=
  w2 * (scale - r2) + w4 * (scale - r4)

def ridgeDiffNum (z d : Int) : Int := (z + d) - z

theorem cohort_conserved (scale w2 r2 w4 r4 : Int) :
    recNeg scale w2 r2 w4 r4 + unrecNeg scale w2 r2 w4 r4 = scale * (w2 + w4) := by
  unfold recNeg unrecNeg
  rw [Int.add_assoc (w2 * r2) (w4 * r4) (w2 * (scale - r2) + w4 * (scale - r4))]
  rw [Int.add_comm (w4 * r4) (w2 * (scale - r2) + w4 * (scale - r4))]
  rw [Int.add_assoc (w2 * (scale - r2)) (w4 * (scale - r4)) (w4 * r4)]
  rw [<- Int.add_assoc (w2 * r2) (w2 * (scale - r2)) (w4 * (scale - r4) + w4 * r4)]
  rw [<- Int.mul_add w2 r2 (scale - r2), Int.add_comm r2 (scale - r2), Int.sub_add_cancel]
  rw [<- Int.mul_add w4 (scale - r4) r4, Int.sub_add_cancel]
  rw [<- Int.add_mul w2 w4 scale, Int.mul_comm (w2 + w4) scale]

theorem recNeg_nonneg {scale w2 r2 w4 r4 : Int}
    (hw2 : 0 <= w2) (hr2 : 0 <= r2) (hw4 : 0 <= w4) (hr4 : 0 <= r4) :
    0 <= recNeg scale w2 r2 w4 r4 :=
  Int.add_nonneg (Int.mul_nonneg hw2 hr2) (Int.mul_nonneg hw4 hr4)

theorem unrecNeg_nonneg {scale w2 r2 w4 r4 : Int}
    (hw2 : 0 <= w2) (hr2 : r2 <= scale) (hw4 : 0 <= w4) (hr4 : r4 <= scale) :
    0 <= unrecNeg scale w2 r2 w4 r4 :=
  Int.add_nonneg
    (Int.mul_nonneg hw2 (Int.sub_nonneg_of_le hr2))
    (Int.mul_nonneg hw4 (Int.sub_nonneg_of_le hr4))

theorem recNeg_le_total {scale w2 r2 w4 r4 : Int}
    (hw2 : 0 <= w2) (hr2 : r2 <= scale) (hw4 : 0 <= w4) (hr4 : r4 <= scale) :
    recNeg scale w2 r2 w4 r4 <= scale * (w2 + w4) := by
  rw [<- cohort_conserved scale w2 r2 w4 r4]
  exact Int.le_add_of_nonneg_right (unrecNeg_nonneg hw2 hr2 hw4 hr4)

theorem recNeg_all_recorded (scale w2 w4 : Int) :
    recNeg scale w2 scale w4 scale = scale * (w2 + w4) := by
  unfold recNeg
  rw [<- Int.add_mul w2 w4 scale, Int.mul_comm (w2 + w4) scale]

theorem unrecNeg_all_recorded (scale w2 w4 : Int) :
    unrecNeg scale w2 scale w4 scale = 0 := by
  unfold unrecNeg
  rw [Int.sub_self, Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem recNeg_none_recorded (scale w2 w4 : Int) : recNeg scale w2 0 w4 0 = 0 := by
  unfold recNeg
  rw [Int.mul_zero w2, Int.mul_zero w4, Int.add_zero]

theorem unrecNeg_none_recorded (scale w2 w4 : Int) :
    unrecNeg scale w2 0 w4 0 = scale * (w2 + w4) := by
  unfold unrecNeg
  rw [Int.sub_zero, <- Int.add_mul w2 w4 scale, Int.mul_comm (w2 + w4) scale]

theorem recNeg_mono_r2 {scale w2 r2a r2b w4 r4 : Int} (hw : 0 <= w2) (hr : r2a <= r2b) :
    recNeg scale w2 r2a w4 r4 <= recNeg scale w2 r2b w4 r4 := by
  unfold recNeg
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hr hw) (w4 * r4)

theorem recNeg_mono_r4 {scale w2 r2 w4 r4a r4b : Int} (hw : 0 <= w4) (hr : r4a <= r4b) :
    recNeg scale w2 r2 w4 r4a <= recNeg scale w2 r2 w4 r4b := by
  unfold recNeg
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hr hw) (w2 * r2)

theorem ridgeDiffNum_exact (z d : Int) : ridgeDiffNum z d = d := by
  unfold ridgeDiffNum
  rw [Int.add_comm z d, Int.add_sub_cancel]

theorem ridgeDiffNum_nonneg {z d : Int} (hd : 0 <= d) : 0 <= ridgeDiffNum z d := by
  rw [ridgeDiffNum_exact]
  exact hd

theorem ridgeDiffNum_zero (z : Int) : ridgeDiffNum z 0 = 0 := by
  rw [ridgeDiffNum_exact]

theorem ridgeProdDen_pos {z d : Int} (hz : 0 < z) (hd : 0 <= d) : 0 < z * (z + d) :=
  Int.mul_pos hz (Int.lt_of_lt_of_le hz (Int.le_add_of_nonneg_right hd))

theorem ridgeDen_ge {z d : Int} (hd : 0 <= d) : z <= z + d :=
  Int.le_add_of_nonneg_right hd

theorem ridgeInv_gap_nonneg {z d y : Int} (hd : 0 <= d) : 0 <= ridgeDiffNum z d * (y * y) := by
  have hsq : 0 <= y * y := by
    match Int.le_total 0 y with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      rw [<- Int.neg_mul_neg y y]
      exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
  exact Int.mul_nonneg (ridgeDiffNum_nonneg hd) hsq

theorem ridgeInv_mono_d {z d1 d2 : Int} (h : d1 <= d2) :
    ridgeDiffNum z d1 <= ridgeDiffNum z d2 := by
  rw [ridgeDiffNum_exact, ridgeDiffNum_exact]
  exact h

theorem recNeg_sample : recNeg 4 12 3 8 2 = 52 := rfl

theorem unrecNeg_sample : unrecNeg 4 12 3 8 2 = 28 := rfl

theorem ridgeDiffNum_sample : ridgeDiffNum 3 5 = 5 := rfl

end SurvivalCensoringRidgeInequality
