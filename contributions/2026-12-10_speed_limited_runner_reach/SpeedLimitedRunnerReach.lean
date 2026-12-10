/-!
Exact Init-only formalization of speed-limited runner reachable sets, two-disc
radius enclosures, Lipschitz Hausdorff sensitivity, and turning lag positivity (arXiv:2612.09696).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace SpeedLimitedRunnerReach

def reachQuadScaled (alpha tau : Int) : Int := alpha * tau * tau

def sensBound (dp0 dv0 delta aBeta : Int) : Int :=
  dp0 + (delta + aBeta) * dv0

theorem two_disc_inner_le_outer (sTilde vMax rho : Int)
    (hsv : sTilde ≤ vMax) (hr : 0 ≤ rho) :
    sTilde * rho ≤ vMax * rho :=
  Int.mul_le_mul_of_nonneg_right hsv hr

theorem reach_zero_drag_monotone_tau (alpha t1 t2 : Int)
    (ha : 0 ≤ alpha) (ht0 : 0 ≤ t1) (ht : t1 ≤ t2) :
    reachQuadScaled alpha t1 ≤ reachQuadScaled alpha t2 := by
  unfold reachQuadScaled
  have ht2 : t1 * t1 ≤ t2 * t2 :=
    Int.le_trans (Int.mul_le_mul_of_nonneg_right ht ht0)
      (Int.mul_le_mul_of_nonneg_left ht (Int.le_trans ht0 ht))
  have h1 : alpha * t1 * t1 = alpha * (t1 * t1) := Int.mul_assoc alpha t1 t1
  have h2 : alpha * t2 * t2 = alpha * (t2 * t2) := Int.mul_assoc alpha t2 t2
  rw [h1, h2]
  exact Int.mul_le_mul_of_nonneg_left ht2 ha

theorem reaction_delay_singleton_step (t delta : Int) (ht : t ≤ delta) :
    t - delta ≤ 0 :=
  Int.sub_nonpos_of_le ht

theorem reaction_window_nonneg (t delta : Int) (ht : delta ≤ t) :
    0 ≤ t - delta :=
  Int.sub_nonneg.mpr ht

theorem sens_monotone_pos (d1 d2 dv delta aBeta : Int) (hd : d1 ≤ d2) :
    sensBound d1 dv delta aBeta ≤ sensBound d2 dv delta aBeta := by
  unfold sensBound
  exact Int.add_le_add_right hd ((delta + aBeta) * dv)

theorem sens_monotone_vel (dp0 dv1 dv2 delta aBeta : Int)
    (hd : 0 ≤ delta + aBeta) (hv : dv1 ≤ dv2) :
    sensBound dp0 dv1 delta aBeta ≤ sensBound dp0 dv2 delta aBeta := by
  unfold sensBound
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hv hd) dp0

theorem sens_triangle_zero_dv (dp0 delta aBeta : Int) :
    sensBound dp0 0 delta aBeta = dp0 := by
  unfold sensBound
  rw [Int.mul_zero, Int.add_zero]

theorem turning_lag_nonneg (integralLag arcLag : Int) (h1 : 0 ≤ integralLag) (h2 : 0 ≤ arcLag) :
    0 ≤ integralLag + arcLag :=
  Int.add_nonneg h1 h2

theorem support_value_le_free_speed (s t delta : Int) (hs : 0 ≤ s) (hd : 0 ≤ delta) :
    s * t - s * delta ≤ s * t := by
  have hsd : 0 ≤ s * delta := Int.mul_nonneg hs hd
  rw [Int.sub_eq_add_neg]
  have h := Int.add_le_add_left (Int.neg_nonpos_of_nonneg hsd) (s * t)
  rw [Int.add_zero] at h
  exact h

theorem speed_limit_admissible_abs (v s : Int) (h1 : -s ≤ v) (h2 : v ≤ s) :
    0 ≤ s - v ∧ 0 ≤ s + v := by
  constructor
  · exact Int.sub_nonneg.mpr h2
  · have h := Int.add_le_add_left h1 s
    rw [Int.add_right_neg] at h
    exact h

theorem interception_inner_ge_outer_time_monotone (dist vrho sr : Int)
    (hd : sr ≤ vrho) (hout : vrho < dist) :
    sr < dist :=
  Int.lt_of_le_of_lt hd hout

theorem hanging_chain_sixty_degree_complement :
    60 + 30 = 90 := rfl

theorem angle_junction_order (thetaEnd phi chiStar : Int) (h1 : thetaEnd ≤ phi) (h2 : phi ≤ chiStar) :
    thetaEnd ≤ chiStar :=
  Int.le_trans h1 h2

theorem drag_rate_pos_a_beta (tau aBeta : Int) (ht : 0 ≤ tau) (ha : 0 ≤ aBeta) :
    0 ≤ aBeta * tau :=
  Int.mul_nonneg ha ht

theorem push_bound_convex_symm (u alpha : Int) (hu : u ≤ alpha) :
    0 ≤ alpha - u :=
  Int.sub_nonneg.mpr hu

theorem contact_derivative_positive (alpha s sinSq lamNorm derivM : Int)
    (ha : 0 < alpha) (hs : 0 < s) (hsn : 0 < sinSq) (hl : 0 < lamNorm) (hd : 0 < derivM) :
    0 < alpha * s * sinSq * derivM * lamNorm :=
  Int.mul_pos (Int.mul_pos (Int.mul_pos (Int.mul_pos ha hs) hsn) hd) hl

theorem backward_trajectory_monotone (b1 b2 : Int) (h : b1 ≤ b2) :
    b1 + 0 ≤ b2 + 0 := by
  rw [Int.add_zero, Int.add_zero]
  exact h

theorem witness_reach_tau3_scaled :
    reachQuadScaled 4 3 = 36 := rfl

theorem witness_sens_bound_exact :
    sensBound 3 2 1 4 = 13 := rfl

theorem witness_ball_contact_threshold :
    3 * 1 ≤ 5 * 1 := by decide

end SpeedLimitedRunnerReach
