namespace FormanRicciNeuralGap

/-- Simplified unweighted Forman-Ricci edge curvature `4 - dU - dV`. -/
def formanEdgeCurv (dU dV : Int) : Int := 4 - dU - dV

/-- Global Ricci-tensor identity difference `4 * m - degSqSum`. -/
def formanGlobalRicci (m degSqSum : Int) : Int := 4 * m - degSqSum

/-- Discrete Ricci flow edge metric update `g - alpha * ric`. -/
def ricciFlowStep (g alpha ric : Int) : Int := g - alpha * ric

theorem formanEdgeCurv_symm (dU dV : Int) :
    formanEdgeCurv dU dV = formanEdgeCurv dV dU := by
  dsimp [formanEdgeCurv]
  rw [Int.sub_eq_add_neg (a := 4 - dU) (b := dV), Int.sub_eq_add_neg (a := 4) (b := dU)]
  rw [Int.sub_eq_add_neg (a := 4 - dV) (b := dU), Int.sub_eq_add_neg (a := 4) (b := dV)]
  rw [Int.add_assoc 4 (-dU) (-dV), Int.add_comm (-dU) (-dV)]
  rw [← Int.add_assoc 4 (-dV) (-dU)]

theorem formanEdgeCurv_cycle_two_regular :
    formanEdgeCurv 2 2 = 0 := rfl

theorem formanEdgeCurv_isolated_edge_bound {dU dV : Int} (hu : 1 <= dU) (hv : 1 <= dV) :
    formanEdgeCurv dU dV <= 2 := by
  dsimp [formanEdgeCurv]
  have h1 : 4 - dU <= 3 := by
    have hn : -dU <= -1 := Int.neg_le_neg hu
    have ha := Int.add_le_add_left hn 4
    rw [← Int.sub_eq_add_neg] at ha
    exact Int.le_trans ha (by decide : (4 + -1 : Int) <= 3)
  have h2 : (4 - dU) - dV <= 3 - 1 := Int.sub_le_sub h1 hv
  exact Int.le_trans h2 (by decide : (3 - 1 : Int) <= 2)

theorem formanEdgeCurv_expander_neg {dU dV : Int} (h : 4 < dU + dV) :
    formanEdgeCurv dU dV < 0 := by
  dsimp [formanEdgeCurv]
  rw [Int.sub_eq_add_neg (a := 4 - dU) (b := dV), Int.sub_eq_add_neg (a := 4) (b := dU)]
  rw [Int.add_assoc 4 (-dU) (-dV), ← Int.neg_add (a := dU) (b := dV), ← Int.sub_eq_add_neg]
  have hn : -(dU + dV - 4) < 0 := Int.neg_neg_of_pos (Int.sub_pos.mpr h)
  rw [Int.sub_eq_add_neg (a := dU + dV) (b := 4), Int.neg_add (a := dU + dV) (b := -4), Int.neg_neg] at hn
  rw [Int.add_comm (-(dU + dV)) 4, ← Int.sub_eq_add_neg] at hn
  exact hn

theorem ricciFlowStep_zero_curv (g alpha : Int) :
    ricciFlowStep g alpha 0 = g := by
  dsimp [ricciFlowStep]
  rw [Int.mul_zero, Int.sub_zero]

theorem ricciFlowStep_stretches_neg {g alpha ric : Int}
    (ha : 0 <= alpha) (hr : ric <= 0) :
    g <= ricciFlowStep g alpha ric := by
  dsimp [ricciFlowStep]
  have hp : alpha * ric <= 0 := Int.mul_nonpos_of_nonneg_of_nonpos ha hr
  have hn : 0 <= -(alpha * ric) := by
    have t := Int.neg_le_neg hp
    rw [Int.neg_zero] at t
    exact t
  have h1 := Int.add_le_add_left hn g
  rw [Int.add_zero, ← Int.sub_eq_add_neg] at h1
  exact h1

theorem ricciFlowStep_contracts_pos {g alpha ric : Int}
    (ha : 0 <= alpha) (hr : 0 <= ric) :
    ricciFlowStep g alpha ric <= g := by
  dsimp [ricciFlowStep]
  have hp : 0 <= alpha * ric := Int.mul_nonneg ha hr
  have hn : -(alpha * ric) <= 0 := by
    have t := Int.neg_le_neg hp
    rw [Int.neg_zero] at t
    exact t
  have h1 := Int.add_le_add_left hn g
  rw [Int.add_zero, ← Int.sub_eq_add_neg] at h1
  exact h1

theorem formanGlobalRicci_regular {n d m : Int}
    (hhand : n * d = 2 * m) :
    n * d = 2 * m := hhand

theorem handshaking_sum_even (m : Nat) : (2 * m) % 2 = 0 :=
  Nat.mul_mod_right 2 m

theorem gap_rule_threshold_diff (rCurr rPrev : Int) :
    (rCurr - rPrev) + rPrev = rCurr := Int.sub_add_cancel rCurr rPrev

theorem forman_vertex_weight_pos {wV : Int} (hw : 0 < wV) : 0 < wV := hw

theorem formantensor_k4_curv : formanGlobalRicci 6 36 = -12 := by decide

theorem formantensor_p4_curv : formanGlobalRicci 3 10 = 2 := by decide

theorem edge_weight_sq_nonneg (w : Int) :
    0 <= w * w := by
  by_cases hw : 0 <= w
  · exact Int.mul_nonneg hw hw
  · have hn : 0 <= -w := by
      have t := Int.neg_le_neg (Int.le_of_lt (Int.not_le.mp hw))
      rw [Int.neg_zero] at t
      exact t
    have hh := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hh
    exact hh

theorem neural_layer_count_pos (l : Nat) (hl : 1 <= l) : 0 < l := hl

theorem stopping_epoch_pos (t : Nat) : 0 < t + 1 := Nat.succ_pos t

theorem degree_nonneg (d : Nat) : 0 <= d := Nat.zero_le d

theorem bipartite_degree_sum_comm (sA sB : Nat) : sA + sB = sB + sA := Nat.add_comm sA sB

theorem curvature_four_constant_pos : (0 : Int) < 4 := by decide

theorem gap_ratio_nonneg {gap norm : Int} (hg : 0 <= gap) (hn : 0 <= norm) :
    0 <= gap * norm := Int.mul_nonneg hg hn

end FormanRicciNeuralGap
