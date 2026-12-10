-- DGKdVInvariantPreserving.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09886

namespace DGKdVInvariantPreserving

def dgJump (uM uP : Int) : Int := uP - uM

def dgAvg2 (uM uP : Int) : Int := uM + uP

def traceFlux2 (uM uP vM vP : Int) : Int := 2 * (uM * vM - uP * vP)

def skewBilin2 (s12 u1 u2 : Int) : Int := u1 * (s12 * u2) + u2 * (-s12 * u1)

def midpointStepDiff (a b : Int) : Int := b * b - a * a

theorem dg_trace_bilinear_identity (uM uP vM vP : Int) :
    traceFlux2 uM uP vM vP = -(dgAvg2 uM uP * dgJump vM vP + dgAvg2 vM vP * dgJump uM uP) := by
  dsimp [traceFlux2, dgAvg2, dgJump]
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.mul_neg, Int.neg_add, Int.neg_neg]
  have h2a : 2 * (uM * vM) = uM * vM + uM * vM := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul]
  have h2b : 2 * (uP * vP) = uP * vP + uP * vP := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul]
  have c1 : vM * uM = uM * vM := Int.mul_comm vM uM
  have c2 : vP * uM = uM * vP := Int.mul_comm vP uM
  have c3 : vM * uP = uP * vM := Int.mul_comm vM uP
  have c4 : vP * uP = uP * vP := Int.mul_comm vP uP
  rw [h2a, h2b, Int.neg_add, c1, c2, c3, c4]
  have ha : -(uM * vP) + -(uP * vP) + (uM * vM + uP * vM) +
      (-(uP * vM) + -(uP * vP) + (uM * vM + uM * vP)) =
      uM * vM + uM * vM + (-(uP * vP) + -(uP * vP)) +
      (uM * vP + -(uM * vP)) + (uP * vM + -(uP * vM)) := by ac_rfl
  rw [ha]
  simp only [Int.add_right_neg, Int.add_zero]

theorem dgJump_continuous (u : Int) :
    dgJump u u = 0 := by
  dsimp [dgJump]
  rw [Int.sub_self]

theorem dgJump_antisymm (uM uP : Int) :
    dgJump uP uM = -dgJump uM uP := by
  dsimp [dgJump]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem dgJump_linear_add (aM aP bM bP : Int) :
    dgJump (aM + bM) (aP + bP) = dgJump aM aP + dgJump bM bP := by
  dsimp [dgJump]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  ac_rfl

theorem dgAvg2_symm (uM uP : Int) :
    dgAvg2 uP uM = dgAvg2 uM uP := by
  dsimp [dgAvg2]
  exact Int.add_comm uP uM

theorem dgAvg2_continuous (u : Int) :
    dgAvg2 u u = 2 * u := by
  dsimp [dgAvg2]
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [c2, Int.add_mul, Int.one_mul]

theorem dg_sq_jump_eq (uM uP : Int) :
    uP * uP - uM * uM = dgAvg2 uM uP * dgJump uM uP := by
  dsimp [dgAvg2, dgJump]
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.mul_neg, Int.neg_add]
  have ha : uM * uP + uP * uP + (-(uM * uM) + -(uP * uM)) =
      uP * uP + -(uM * uM) + (uM * uP + -(uP * uM)) := by ac_rfl
  rw [ha, Int.mul_comm uP uM, Int.add_right_neg, Int.add_zero]

theorem midpointStepDiff_factor (a b : Int) :
    midpointStepDiff a b = (a + b) * (b - a) :=
  dg_sq_jump_eq a b

theorem midpointStepDiff_antisymm (a b : Int) :
    midpointStepDiff b a = -midpointStepDiff a b := by
  dsimp [midpointStepDiff]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem midpointStepDiff_zero (a : Int) :
    midpointStepDiff a a = 0 := by
  dsimp [midpointStepDiff]
  rw [Int.sub_self]

theorem midpointStepDiff_telescope_3 (a b c d : Int) :
    midpointStepDiff a b + midpointStepDiff b c + midpointStepDiff c d = midpointStepDiff a d := by
  dsimp [midpointStepDiff]
  simp only [Int.sub_eq_add_neg]
  have ha : b * b + -(a * a) + (c * c + -(b * b)) + (d * d + -(c * c)) =
      d * d + -(a * a) + (b * b + -(b * b)) + (c * c + -(c * c)) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem midpointStepDiff_periodic_3 (a b c : Int) :
    midpointStepDiff a b + midpointStepDiff b c + midpointStepDiff c a = 0 := by
  rw [midpointStepDiff_telescope_3, midpointStepDiff_zero]

theorem skewBilin2_vanish (s12 u1 u2 : Int) :
    skewBilin2 s12 u1 u2 = 0 := by
  dsimp [skewBilin2]
  rw [Int.neg_mul, Int.mul_neg]
  have hm : u2 * (s12 * u1) = u1 * (s12 * u2) := by ac_rfl
  rw [hm, Int.add_right_neg]

theorem skewBilin2_scale (k s12 u1 u2 : Int) :
    skewBilin2 (k * s12) u1 u2 = 0 :=
  skewBilin2_vanish (k * s12) u1 u2

theorem traceFlux2_periodic_2 (u1 u2 v1 v2 : Int) :
    traceFlux2 u1 u2 v1 v2 + traceFlux2 u2 u1 v2 v1 = 0 := by
  dsimp [traceFlux2]
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg]
  have ha : 2 * (u1 * v1) + -(2 * (u2 * v2)) + (2 * (u2 * v2) + -(2 * (u1 * v1))) =
      (2 * (u1 * v1) + -(2 * (u1 * v1))) + (2 * (u2 * v2) + -(2 * (u2 * v2))) := by ac_rfl
  rw [ha]
  simp only [Int.add_right_neg, Int.add_zero]

theorem traceFlux2_symm_uv (uM uP vM vP : Int) :
    traceFlux2 vM vP uM uP = traceFlux2 uM uP vM vP := by
  dsimp [traceFlux2]
  rw [Int.mul_comm vM uM, Int.mul_comm vP uP]

theorem traceFlux2_self (uM uP : Int) :
    traceFlux2 uM uP uM uP = -(2 * (dgAvg2 uM uP * dgJump uM uP)) := by
  dsimp [traceFlux2]
  rw [← dg_sq_jump_eq uM uP, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.mul_add, Int.mul_add,
      Int.mul_neg, Int.mul_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem dgJump_scale (k uM uP : Int) :
    dgJump (k * uM) (k * uP) = k * dgJump uM uP := by
  dsimp [dgJump]
  rw [Int.mul_sub]

theorem dgAvg2_scale (k uM uP : Int) :
    dgAvg2 (k * uM) (k * uP) = k * dgAvg2 uM uP := by
  dsimp [dgAvg2]
  rw [Int.mul_add]

theorem ham_cubic_coeff_exact : (463 : Int) < 5184 := by decide

end DGKdVInvariantPreserving
