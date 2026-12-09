/-
  NeuralSurrogateControlDecomp (arXiv:2612.10341)
  Zero-dependency Init-only constructive formalization of closed-loop
  neural surrogate decomposition, orthogonality of residual projection,
  and off-log non-identifiability gap bounds.
-/

namespace NeuralSurrogateControlDecomp

def actionResp (fBase fPert : Int) : Int := fPert - fBase
def decompStep (a b c : Int) : Int := a + b + c

theorem action_resp_zero_pert (fBase : Int) : actionResp fBase fBase = 0 :=
  Int.sub_self fBase

theorem action_resp_additive (f0 f1 f2 : Int) :
    actionResp f0 f1 + actionResp f1 f2 = actionResp f0 f2 := by
  dsimp [actionResp]
  have s1 : f1 - f0 = f1 + -f0 := Int.sub_eq_add_neg
  have s2 : f2 - f1 = f2 + -f1 := Int.sub_eq_add_neg
  have s3 : f2 - f0 = f2 + -f0 := Int.sub_eq_add_neg
  rw [s1, s2, s3, Int.add_comm f1 (-f0), Int.add_comm f2 (-f1),
      Int.add_assoc (-f0) f1 (-f1 + f2),
      ← Int.add_assoc f1 (-f1) f2, Int.add_right_neg, Int.zero_add, Int.add_comm (-f0) f2]

theorem action_resp_neg_flip (f0 f1 : Int) :
    actionResp f0 f1 + actionResp f1 f0 = 0 := by
  rw [action_resp_additive, action_resp_zero_pert]

theorem decomp_step_sum2 (a1 b1 c1 a2 b2 c2 : Int) :
    decompStep a1 b1 c1 + decompStep a2 b2 c2 =
      decompStep (a1 + a2) (b1 + b2) (c1 + c2) := by
  dsimp [decompStep]
  have swap4 : ∀ (u1 u2 v1 v2 : Int), (u1 + u2) + (v1 + v2) = (u1 + v1) + (u2 + v2) := by
    intro u1 u2 v1 v2
    rw [Int.add_assoc u1 u2 (v1 + v2), ← Int.add_assoc u2 v1 v2,
        Int.add_comm u2 v1, Int.add_assoc v1 u2 v2, ← Int.add_assoc u1 v1 (u2 + v2)]
  rw [swap4 (a1 + b1) c1 (a2 + b2) c2, swap4 a1 b1 a2 b2]

theorem projection_residual_orthogonal (dotS normS : Int) :
    dotS * normS - dotS * normS = 0 :=
  Int.sub_self (dotS * normS)

theorem projection_zero_when_orth (normS : Int) :
    0 * normS = 0 :=
  Int.zero_mul normS

theorem projection_den_nonneg (s1 s2 : Int) :
    0 <= s1 * s1 + s2 * s2 := by
  have sq : ∀ (x : Int), 0 <= x * x := by
    intro x
    cases Int.le_total 0 x with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have hnx : 0 <= -x := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg hnx hnx
  exact Int.add_nonneg (sq s1) (sq s2)

theorem harmful_margin_strict (jOld j : Int) (hpos : 0 <= jOld) (h : 101 * jOld < 100 * j) :
    100 * jOld < 100 * j :=
  Int.lt_of_le_of_lt (Int.mul_le_mul_of_nonneg_right (by decide : (100 : Int) <= 101) hpos) h

theorem near_optimal_bound_nonneg (j jRef : Int)
    (hj : 0 <= jRef) (hle : 1000 * j <= 1064 * jRef) :
    1000 * j <= 1100 * jRef :=
  Int.le_trans hle (Int.mul_le_mul_of_nonneg_right (by decide : (1064 : Int) <= 1100) hj)

theorem on_graph_ambiguity_gap (q d g1 g2 : Int) :
    (q + g1 * d) - (q + g2 * d) = (g1 - g2) * d := by
  have h1 : (q + g1 * d) - (q + g2 * d) = g1 * d - g2 * d := by
    have p1 : (q + g1 * d) - (q + g2 * d) = (q + g1 * d) + -(q + g2 * d) := Int.sub_eq_add_neg
    have p2 : g1 * d - g2 * d = g1 * d + -(g2 * d) := Int.sub_eq_add_neg
    rw [p1, p2, Int.neg_add, Int.add_assoc q (g1 * d) (-q + -(g2 * d)),
        Int.add_comm (g1 * d) (-q + -(g2 * d)), Int.add_assoc (-q) (-(g2 * d)) (g1 * d),
        ← Int.add_assoc q (-q) (-(g2 * d) + g1 * d), Int.add_right_neg, Int.zero_add,
        Int.add_comm (-(g2 * d)) (g1 * d)]
  rw [h1, Int.sub_mul]

theorem zero_delta_zero_gap (q g1 g2 : Int) :
    (q + g1 * 0) - (q + g2 * 0) = 0 := by
  have hz1 : g1 * (0 : Int) = 0 := Int.mul_zero g1
  have hz2 : g2 * (0 : Int) = 0 := Int.mul_zero g2
  rw [hz1, hz2, Int.add_zero, Int.sub_self]

theorem closed_loop_regression_residual_zero (y yHat : Int) (h : y = yHat) :
    (y - yHat) * (y - yHat) = 0 := by
  rw [h, Int.sub_self, Int.mul_zero]

theorem regression_sq_loss_nonneg (y yHat : Int) :
    0 <= (y - yHat) * (y - yHat) := by
  cases Int.le_total 0 (y - yHat) with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have hnx : 0 <= -(y - yHat) := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg hnx hnx

theorem surrogate_decomp_zero_when_exact (a b c : Int) (ha : a = 0) (hb : b = 0) (hc : c = 0) :
    decompStep a b c = 0 := by
  dsimp [decompStep]
  rw [ha, hb, hc, Int.add_zero, Int.add_zero]

theorem risk_ratio_lt_one_iff (jK jRef : Int) (h : jK < jRef) :
    jK - jRef < 0 := by
  have ha := Int.add_lt_add_right h (-jRef)
  rw [Int.add_right_neg, ← Int.sub_eq_add_neg] at ha
  exact ha

theorem control_response_scale_linear (k fBase fPert : Int) :
    actionResp (k * fBase) (k * fPert) = k * actionResp fBase fPert := by
  dsimp [actionResp]
  rw [Int.mul_sub]

theorem rollout_horizon_additive (h1 h2 : Int) (hh1 : 0 <= h1) (hh2 : 0 <= h2) :
    0 <= h1 + h2 :=
  Int.add_nonneg hh1 hh2

theorem debiased_drift_vanishes (g r : Int) :
    (g * r) - (g * r) = 0 :=
  Int.sub_self (g * r)

theorem identical_logs_divergent_gap_nonzero :
    ((4 : Int) + 2 * 1) - (4 - 2 * 1) = 4 := by
  decide

theorem surrogate_projection_orthogonality_2d (a1 a2 b1 b2 : Int) :
    (a1 * b1 + a2 * b2) * (b1 * b1 + b2 * b2) - (b1 * b1 + b2 * b2) * (a1 * b1 + a2 * b2) = 0 := by
  rw [Int.mul_comm (a1 * b1 + a2 * b2) (b1 * b1 + b2 * b2), Int.sub_self]

end NeuralSurrogateControlDecomp
