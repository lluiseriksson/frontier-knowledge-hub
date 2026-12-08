/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11381
  Tan et al. — Diffusion PINT Path Attribution Sum & Norm Positivity
  (20 theorems, Init-only).
-/

namespace DiffusionPintAttributionSum

def pintStep (eta jac grad : Int) : Int := -(eta * jac * grad)

def pintSum2 (e1 j1 g1 e2 j2 g2 : Int) : Int :=
  pintStep e1 j1 g1 + pintStep e2 j2 g2

def pintScore (a1 a2 : Int) : Int := a1 * a1 + a2 * a2

theorem pint_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem pintStep_zero_lr (jac grad : Int) : pintStep 0 jac grad = 0 := by
  unfold pintStep
  rw [Int.zero_mul, Int.zero_mul, Int.neg_zero]

theorem pintStep_zero_jac (eta grad : Int) : pintStep eta 0 grad = 0 := by
  unfold pintStep
  rw [Int.mul_zero, Int.zero_mul, Int.neg_zero]

theorem pintStep_zero_grad (eta jac : Int) : pintStep eta jac 0 = 0 := by
  unfold pintStep
  rw [Int.mul_zero, Int.neg_zero]

theorem pintStep_neg_grad (eta jac grad : Int) :
    pintStep eta jac (-grad) = -(pintStep eta jac grad) := by
  unfold pintStep
  rw [Int.mul_neg (eta * jac) grad]

theorem pintStep_add_lr (e1 e2 jac grad : Int) :
    pintStep (e1 + e2) jac grad = pintStep e1 jac grad + pintStep e2 jac grad := by
  unfold pintStep
  rw [Int.add_mul e1 e2 jac, Int.add_mul (e1 * jac) (e2 * jac) grad, @Int.neg_add (e1 * jac * grad) (e2 * jac * grad)]

theorem pintStep_add_grad (eta jac g1 g2 : Int) :
    pintStep eta jac (g1 + g2) = pintStep eta jac g1 + pintStep eta jac g2 := by
  unfold pintStep
  rw [Int.mul_add (eta * jac) g1 g2, @Int.neg_add (eta * jac * g1) (eta * jac * g2)]

theorem pintStep_nonpos {eta jac grad : Int} (he : 0 <= eta) (hj : 0 <= jac) (hg : 0 <= grad) :
    pintStep eta jac grad <= 0 :=
  Int.neg_nonpos_of_nonneg (Int.mul_nonneg (Int.mul_nonneg he hj) hg)

theorem pintSum2_comm (e1 j1 g1 e2 j2 g2 : Int) :
    pintSum2 e1 j1 g1 e2 j2 g2 = pintSum2 e2 j2 g2 e1 j1 g1 :=
  Int.add_comm _ _

theorem pintSum2_zero_tail (e1 j1 g1 jac grad : Int) :
    pintSum2 e1 j1 g1 0 jac grad = pintStep e1 j1 g1 := by
  unfold pintSum2
  rw [pintStep_zero_lr, Int.add_zero]

theorem pintScore_nonneg (a1 a2 : Int) : 0 <= pintScore a1 a2 :=
  Int.add_nonneg (pint_sq_nonneg a1) (pint_sq_nonneg a2)

theorem pintScore_zero : pintScore 0 0 = 0 := rfl

theorem pintScore_comm (a1 a2 : Int) : pintScore a1 a2 = pintScore a2 a1 :=
  Int.add_comm (a1 * a1) (a2 * a2)

theorem pintScore_even (a1 a2 : Int) : pintScore (-a1) (-a2) = pintScore a1 a2 := by
  unfold pintScore
  rw [Int.neg_mul_neg a1 a1, Int.neg_mul_neg a2 a2]

theorem pintScore_ge_first (a1 a2 : Int) : a1 * a1 <= pintScore a1 a2 := by
  unfold pintScore
  have h := Int.add_le_add_left (pint_sq_nonneg a2) (a1 * a1)
  rw [Int.add_zero] at h
  exact h

theorem pintScore_ge_second (a1 a2 : Int) : a2 * a2 <= pintScore a1 a2 := by
  rw [pintScore_comm]
  exact pintScore_ge_first a2 a1

theorem pintScore_mono_nonneg {a1 b1 a2 b2 : Int}
    (ha0 : 0 <= a1) (ha : a1 <= b1) (hb0 : 0 <= a2) (hb : a2 <= b2) :
    pintScore a1 a2 <= pintScore b1 b2 :=
  Int.add_le_add (Int.mul_le_mul ha ha ha0 (Int.le_trans ha0 ha))
                 (Int.mul_le_mul hb hb hb0 (Int.le_trans hb0 hb))

theorem pintStep_sample : pintStep 2 3 4 = -24 := rfl

theorem pintSum2_sample : pintSum2 1 2 3 2 1 4 = -14 := rfl

theorem pintScore_sample : pintScore 3 4 = 25 := rfl

end DiffusionPintAttributionSum
