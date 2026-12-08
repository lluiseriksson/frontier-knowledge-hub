/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11634
  Yoo et al. — R-HDLO Hollow Deformable Linear Object Predictive Dynamics
  (20 theorems, Init-only).
-/

namespace RHdloPredictiveDynamicsBounds

def nextPos (c b r : Int) : Int := c + b + r

def stepDelta (b r : Int) : Int := b + r

theorem nextPos_zero_all (c : Int) : nextPos c 0 0 = c := by
  unfold nextPos
  rw [Int.add_zero, Int.add_zero]

theorem nextPos_zero_res (c b : Int) : nextPos c b 0 = c + b :=
  Int.add_zero (c + b)

theorem nextPos_zero_base (c r : Int) : nextPos c 0 r = c + r := by
  unfold nextPos
  rw [Int.add_zero]

theorem nextPos_eq_add_step (c b r : Int) : nextPos c b r = c + stepDelta b r := by
  unfold nextPos stepDelta
  exact Int.add_assoc c b r

theorem nextPos_disp_cancel (c b r : Int) : nextPos c b r - c = stepDelta b r := by
  rw [nextPos_eq_add_step, Int.add_comm c (stepDelta b r), Int.add_sub_cancel]

theorem nextPos_two_steps (c b1 r1 b2 r2 : Int) :
    nextPos (nextPos c b1 r1) b2 r2 - c = stepDelta b1 r1 + stepDelta b2 r2 := by
  rw [nextPos_eq_add_step, nextPos_eq_add_step, Int.add_assoc c (stepDelta b1 r1) (stepDelta b2 r2)]
  rw [Int.add_comm c (stepDelta b1 r1 + stepDelta b2 r2), Int.add_sub_cancel]

theorem stepDelta_comm (b r : Int) : stepDelta b r = stepDelta r b :=
  Int.add_comm b r

theorem stepDelta_cancel_opp (x : Int) : stepDelta x (-x) = 0 :=
  Int.add_right_neg x

theorem stepDelta_mono_b {b1 b2 r : Int} (h : b1 <= b2) :
    stepDelta b1 r <= stepDelta b2 r :=
  Int.add_le_add_right h r

theorem stepDelta_mono_r {b r1 r2 : Int} (h : r1 <= r2) :
    stepDelta b r1 <= stepDelta b r2 :=
  Int.add_le_add_left h b

theorem hdlo_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg : 0 <= -u := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm : 0 <= (-u) * (-u) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem stepDelta_sq_nonneg (b r : Int) : 0 <= stepDelta b r * stepDelta b r :=
  hdlo_sq_nonneg _

theorem hdlo_quad_gap (b r : Int) :
    (b + r) * (b + r) + (b - r) * (b - r) = 2 * (b * b + r * r) := by
  rw [@Int.sub_eq_add_neg b r]
  rw [Int.add_mul b r (b + r), @Int.mul_add b b r, @Int.mul_add r b r]
  rw [Int.add_mul b (-r) (b + -r), @Int.mul_add b b (-r), @Int.mul_add (-r) b (-r)]
  rw [Int.neg_mul, Int.mul_neg, Int.mul_neg, Int.neg_mul r r, Int.neg_neg]
  have hrb : r * b = b * r := Int.mul_comm r b
  rw [hrb]
  have hadd : (b * b + b * r) + (b * r + r * r) = (b * b + r * r) + (b * r + b * r) := by
    rw [Int.add_assoc (b * b) (b * r) (b * r + r * r), <- Int.add_assoc (b * r) (b * r) (r * r)]
    rw [Int.add_comm (b * r + b * r) (r * r), <- Int.add_assoc (b * b) (r * r) (b * r + b * r)]
  have hsub : (b * b + -(b * r)) + (-(b * r) + r * r) = (b * b + r * r) + (-(b * r) + -(b * r)) := by
    rw [Int.add_assoc (b * b) (-(b * r)) (-(b * r) + r * r), <- Int.add_assoc (-(b * r)) (-(b * r)) (r * r)]
    rw [Int.add_comm (-(b * r) + -(b * r)) (r * r), <- Int.add_assoc (b * b) (r * r) (-(b * r) + -(b * r))]
  rw [hadd, hsub, Int.add_assoc (b * b + r * r) (b * r + b * r)]
  rw [Int.add_comm (b * b + r * r) (-(b * r) + -(b * r))]
  rw [<- Int.add_assoc (b * r + b * r) (-(b * r) + -(b * r)) (b * b + r * r)]
  rw [<- @Int.neg_add (b * r) (b * r), Int.add_right_neg, Int.zero_add, <- Int.two_mul (b * b + r * r)]

theorem stepDelta_sq_le_double (b r : Int) :
    stepDelta b r * stepDelta b r <= 2 * (b * b + r * r) := by
  unfold stepDelta
  have hnn : 0 <= (b - r) * (b - r) := hdlo_sq_nonneg (b - r)
  have h := Int.add_le_add_left hnn ((b + r) * (b + r))
  rw [Int.add_zero, hdlo_quad_gap] at h
  exact h

theorem nextPos_shift (c b r s : Int) : nextPos (c + s) b r = nextPos c b r + s := by
  unfold nextPos
  rw [Int.add_assoc c s b, Int.add_comm s b, <- Int.add_assoc c b s]
  rw [Int.add_assoc (c + b) s r, Int.add_comm s r, <- Int.add_assoc (c + b) r s]

theorem nextPos_mono_c {c1 c2 b r : Int} (h : c1 <= c2) :
    nextPos c1 b r <= nextPos c2 b r := by
  unfold nextPos
  exact Int.add_le_add_right (Int.add_le_add_right h b) r

theorem nextPos_at_neg_delta (c d : Int) : nextPos c d (-d) = c := by
  rw [nextPos_eq_add_step, stepDelta_cancel_opp, Int.add_zero]

theorem stepDelta_zero_zero : stepDelta 0 0 = 0 := rfl

theorem nextPos_sample : nextPos 10 3 (-1) = 12 := rfl

theorem stepDelta_sample : stepDelta 5 2 = 7 := rfl

end RHdloPredictiveDynamicsBounds
