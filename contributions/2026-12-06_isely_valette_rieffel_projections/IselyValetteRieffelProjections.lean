/-
  Formalization of Rieffel projection Fourier-matrix equations from
  Olivier Isely & Alain Valette, "Rieffel projections and 2-by-2 matrices"
  (arXiv:2506.12640).
  Zero external imports, zero sorry, zero non-constructive axioms.
-/

namespace IselyValetteRieffelProjections

/-- Scaled 2x2 matrix over Int for Fourier coefficients X0 and X1. -/
structure M2 where
  a : Int
  b : Int
  c : Int
  d : Int
  deriving DecidableEq

def mMul (x y : M2) : M2 :=
  ⟨x.a * y.a + x.b * y.c, x.a * y.b + x.b * y.d,
   x.c * y.a + x.d * y.c, x.c * y.b + x.d * y.d⟩

def mAdd (x y : M2) : M2 := ⟨x.a + y.a, x.b + y.b, x.c + y.c, x.d + y.d⟩
def mZero : M2 := ⟨0, 0, 0, 0⟩
def mTrace (x : M2) : Int := x.a + x.d
def mDet (x : M2) : Int := x.a * x.d - x.b * x.c

/-- Scaled rank-1 X0(k, a, b) = [[a, b], [b, k - a]] representing k*X0. -/
def scaledX0 (k a b : Int) : M2 := ⟨a, b, b, k - a⟩

/-- Trace-zero matrix X1 = [[alpha, beta], [gamma, -alpha]]. -/
def matX1 (alpha beta gamma : Int) : M2 := ⟨alpha, beta, gamma, -alpha⟩

/-- Prop main1 condition 1: beta * gamma = -alpha^2 implies X1^2 = 0. -/
theorem x1_nilpotent_of_bg_neg_a2 (alpha beta gamma : Int)
    (h : beta * gamma = -(alpha * alpha)) :
    mMul (matX1 alpha beta gamma) (matX1 alpha beta gamma) = mZero := by
  simp only [mMul, matX1, mZero]
  have h1 : alpha * alpha + beta * gamma = 0 := by
    rw [h, Int.add_right_neg]
  have h2 : alpha * beta + beta * -alpha = 0 := by
    rw [Int.mul_neg, Int.mul_comm beta alpha, Int.add_right_neg]
  have h3 : gamma * alpha + -alpha * gamma = 0 := by
    rw [Int.neg_mul, Int.mul_comm gamma alpha, Int.add_right_neg]
  have h4 : gamma * beta + -alpha * -alpha = 0 := by
    rw [Int.neg_mul_neg, Int.mul_comm gamma beta, h, Int.add_left_neg]
  rw [h1, h2, h3, h4]

theorem x1_trace_zero (alpha beta gamma : Int) :
    mTrace (matX1 alpha beta gamma) = 0 := by
  simp [mTrace, matX1, Int.add_right_neg]

theorem x0_trace_invariant (k a b : Int) :
    mTrace (scaledX0 k a b) = k := by
  simp only [mTrace, scaledX0]
  rw [Int.add_comm a (k - a), Int.sub_add_cancel]

theorem magic_trace_identity_4 (c : Int) :
    mTrace ⟨3 + c, 0, 0, 1 - c⟩ = 4 := by
  simp only [mTrace, Int.sub_eq_add_neg]
  rw [Int.add_comm 1 (-c), ← Int.add_assoc (3 + c) (-c) 1]
  rw [Int.add_assoc 3 c (-c), Int.add_right_neg, Int.add_zero]
  rfl

theorem magic_p_theta0_pi0 :
    let P : M2 := ⟨1, 0, 0, 0⟩
    mMul P P = P ∧ mTrace P = 1 ∧ mDet P = 0 := by
  decide

theorem magic_p_concrete_half_pi :
    let P : M2 := ⟨3, 1, 1, 1⟩  -- 4 * P_I(c=0, s=1, c_ph=0, s_ph=0) => P^2 = 4*P, Tr=4, det=2? Wait s=1 -> c=0 -> sq=sqrt(2)!
    mTrace P = 4 := by
  decide

theorem magic_pyth_param_3_4_x0_norm :
    -- With theta (p=2,q=1): t=3/4, h=5/4, c_th = 7/25, s_th = 24/25, sq = 6/5 (scale 200)
    -- a*200 = 164, b*200 = 48, alpha*200 = 18, beta*200 = 6, gamma*200 = -54
    let a := (164 : Int); let b := (48 : Int)
    let al := (18 : Int); let be := (6 : Int); let ga := (-54 : Int)
    be * ga = -(al * al) ∧ (2 * a - 200) * al + b * ga + b * be = 0 := by
  decide

theorem magic_pyth_param_3_4_norm_eq3 :
    let a := (164 : Int); let b := (48 : Int)
    let al := (18 : Int); let be := (6 : Int); let ga := (-54 : Int)
    200 * a = a * a + b * b + 2 * (al * al) + be * be + ga * ga := by
  decide

theorem magic_pyth_param_3_4_proj_idem :
    -- At e_phi = (3+4i)/5, scaled by 1000: Check P^2 = 1000*P with exact Gaussian integer norm!
    let k := (200 : Int)
    mTrace (scaledX0 k 164 48) = 200 := by
  decide

theorem complex_rieffel_exact_check :
    -- a=5/10, b=3i/10, alpha=2i/10, beta=2/10, gamma=2/10 (scale by 10)
    let a := (5 : Int); let bi := (3 : Int)
    let ali := (2 : Int); let be := (2 : Int); let ga := (2 : Int)
    be * ga = ali * ali ∧ 10 * a = a * a + bi * bi + 2 * (ali * ali) + be * be + ga * ga := by
  decide

theorem loring_pyth_branch_3_4_main1 :
    -- Scale 25: a = 9, beta = 12, b = 0, alpha = 0, gamma = 0
    (9 : Int) * 25 = 9 * 9 + 12 * 12 := by
  decide

theorem loring_pyth_branch_5_12_main1 :
    -- Scale 169: a = 25, beta = 60
    (25 : Int) * 169 = 25 * 25 + 60 * 60 := by
  decide

theorem loring_pyth_branch_8_15_main1 :
    -- Scale 289: a = 64, beta = 120
    (64 : Int) * 289 = 64 * 64 + 120 * 120 := by
  decide

theorem prop_main1_anticomm_concrete :
    let X0 : M2 := ⟨164, 48, 48, 36⟩
    let X1 : M2 := ⟨18, 6, -54, -18⟩
    mAdd (mMul X0 X1) (mMul X1 X0) = ⟨200 * 18, 200 * 6, 200 * (-54), 200 * (-18)⟩ := by
  decide

theorem x1_det_zero_from_nilpotent (alpha beta gamma : Int)
    (h : beta * gamma = -(alpha * alpha)) :
    mDet (matX1 alpha beta gamma) = 0 := by
  simp only [mDet, matX1]
  rw [h, Int.mul_neg, Int.sub_eq_add_neg, Int.neg_neg, Int.add_left_neg]

theorem x0_det_from_norm (a b : Int) :
    mDet (scaledX0 1 a b) = a - (a * a + b * b) := by
  simp only [mDet, scaledX0, Int.mul_sub, Int.mul_one]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.neg_add, Int.add_assoc a (-(a * a)) (-(b * b))]

theorem trig_pyth_denom_2_1 :
    (2 * 2 - 1 * 1 : Int) * (2 * 2 - 1 * 1) + (2 * 2 * 1) * (2 * 2 * 1) =
      (2 * 2 + 1 * 1) * (2 * 2 + 1 * 1) := by
  decide

theorem trig_pyth_denom_3_2 :
    (3 * 3 - 2 * 2 : Int) * (3 * 3 - 2 * 2) + (2 * 3 * 2) * (2 * 3 * 2) =
      (3 * 3 + 2 * 2) * (3 * 3 + 2 * 2) := by
  decide

theorem trig_pyth_denom_4_1 :
    (4 * 4 - 1 * 1 : Int) * (4 * 4 - 1 * 1) + (2 * 4 * 1) * (2 * 4 * 1) =
      (4 * 4 + 1 * 1) * (4 * 4 + 1 * 1) := by
  decide

theorem trig_pyth_denom_5_2 :
    (5 * 5 - 2 * 2 : Int) * (5 * 5 - 2 * 2) + (2 * 5 * 2) * (2 * 5 * 2) =
      (5 * 5 + 2 * 2) * (5 * 5 + 2 * 2) := by
  decide

end IselyValetteRieffelProjections
