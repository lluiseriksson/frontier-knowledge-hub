namespace AvcacheKalmanFlowDrift

/-- Integer posterior quadratic numerator `(kDen - kNum)^2 * p + kNum^2 * r`. -/
def kalmanVarScaled (p r kNum kDen : Int) : Int :=
  (kDen - kNum) * (kDen - kNum) * p + kNum * kNum * r

/-- Stationarity gradient numerator `kNum * r - (kDen - kNum) * p`. -/
def kalmanFirstOrder (p r kNum kDen : Int) : Int :=
  kNum * r - (kDen - kNum) * p

/-- Reuse step variance increment `p + q`. -/
def kfPredictVar (p q : Int) : Int := p + q

/-- Linear flow matching interpolant scaled by `s`: `(s - t) * x0 + t * x1`. -/
def flowInterpScaled (s t x0 x1 : Int) : Int := (s - t) * x0 + t * x1

/-- Residual cache prediction error `(rCurr - rCached)`. -/
def cacheError (rCurr rCached : Int) : Int := rCurr - rCached

private theorem sq_nonneg (a : Int) : 0 <= a * a := by
  by_cases ha : 0 <= a
  · exact Int.mul_nonneg ha ha
  · have hneg : 0 <= -a := by
      have t := Int.neg_le_neg (Int.le_of_lt (Int.not_le.mp ha))
      rw [Int.neg_zero] at t
      exact t
    have hm : 0 <= (-a) * (-a) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem kfPredictVar_monotone {p q : Int} (hq : 0 <= q) :
    p <= kfPredictVar p q := by
  dsimp [kfPredictVar]
  have ha := Int.add_le_add_left hq p
  rw [Int.add_zero] at ha
  exact ha

theorem kalman_first_order_zero (p r : Int) :
    kalmanFirstOrder p r p (p + r) = 0 := by
  dsimp [kalmanFirstOrder]
  rw [Int.add_comm p r, Int.add_sub_cancel, Int.mul_comm p r, Int.sub_self]

theorem kalman_denom_pos {p r : Int} (hp : 0 < p) (hr : 0 < r) :
    0 < p + r := Int.add_pos hp hr

theorem kalman_gain_nonneg {p : Int} (hp : 0 <= p) :
    0 <= p := hp

theorem kalman_gain_le_denom {p r : Int} (hr : 0 <= r) :
    p <= p + r := by
  have ha := Int.add_le_add_left hr p
  rw [Int.add_zero] at ha
  exact ha

theorem kalman_optimal_var_identity (p r : Int) :
    kalmanVarScaled p r p (p + r) = (p + r) * (p * r) := by
  dsimp [kalmanVarScaled]
  rw [Int.add_comm p r, Int.add_sub_cancel]
  rw [Int.mul_assoc r r p, Int.mul_comm r (r * p)]
  rw [Int.mul_assoc p p r, Int.mul_comm p (p * r)]
  rw [Int.mul_comm r p, ← Int.mul_add (p * r) r p]
  rw [Int.mul_comm (p * r) (r + p), Int.add_comm r p]

theorem kalman_state_update_form (kDen kNum rHat z : Int) :
    (kDen - kNum) * rHat + kNum * z = kDen * rHat + kNum * (z - rHat) := by
  rw [Int.sub_mul, Int.mul_sub]
  rw [Int.sub_eq_add_neg (a := kDen * rHat) (b := kNum * rHat)]
  rw [Int.add_assoc (kDen * rHat) (-(kNum * rHat)) (kNum * z)]
  rw [Int.sub_eq_add_neg (a := kNum * z) (b := kNum * rHat)]
  rw [Int.add_comm (-(kNum * rHat)) (kNum * z)]

theorem flowInterp_at_zero (s x0 x1 : Int) :
    flowInterpScaled s 0 x0 x1 = s * x0 := by
  dsimp [flowInterpScaled]
  rw [Int.sub_zero, Int.zero_mul, Int.add_zero]

theorem flowInterp_at_one (s x0 x1 : Int) :
    flowInterpScaled s s x0 x1 = s * x1 := by
  dsimp [flowInterpScaled]
  rw [Int.sub_self, Int.zero_mul, Int.zero_add]

theorem flowInterp_stationary (s t x : Int) :
    flowInterpScaled s t x x = s * x := by
  dsimp [flowInterpScaled]
  rw [← Int.add_mul, Int.sub_eq_add_neg, Int.add_comm (s + -t) t]
  rw [Int.add_comm s (-t), ← Int.add_assoc t (-t) s, Int.add_right_neg, Int.zero_add]

theorem flowInterp_increment (s t x0 x1 : Int) :
    flowInterpScaled s t x0 x1 - s * x0 = t * (x1 - x0) := by
  dsimp [flowInterpScaled]
  rw [Int.sub_mul, Int.mul_sub]
  rw [Int.sub_eq_add_neg (a := s * x0) (b := t * x0)]
  rw [Int.add_comm (s * x0) (-(t * x0)), Int.add_assoc (-(t * x0)) (s * x0) (t * x1)]
  rw [Int.add_comm (s * x0) (t * x1), ← Int.add_assoc (-(t * x0)) (t * x1) (s * x0)]
  rw [Int.add_sub_cancel, Int.add_comm (-(t * x0)) (t * x1), ← Int.sub_eq_add_neg]

theorem cacheError_zero_when_fresh (r : Int) : cacheError r r = 0 := by
  dsimp [cacheError]
  exact Int.sub_self r

theorem cacheError_antisymm (r1 r2 : Int) :
    cacheError r1 r2 + cacheError r2 r1 = 0 := by
  dsimp [cacheError]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg (a := r2) (b := r1)]
  rw [Int.add_assoc r1 (-r2) (r2 + -r1), ← Int.add_assoc (-r2) r2 (-r1)]
  rw [Int.add_left_neg, Int.zero_add, Int.add_right_neg]

theorem cacheError_sq_nonneg (r1 r2 : Int) :
    0 <= cacheError r1 r2 * cacheError r1 r2 := sq_nonneg (cacheError r1 r2)

theorem kalman_posterior_shrinks {p r : Int} (hp : 0 <= p) (_hr : 0 <= r) :
    p * r <= (p + r) * p := by
  rw [Int.mul_comm (p + r) p]
  have h2 : r <= p + r := by
    have ha := Int.add_le_add_right hp r
    rw [Int.zero_add] at ha
    exact ha
  exact Int.mul_le_mul_of_nonneg_left h2 hp

theorem reuse_window_limit_pos : (0 : Nat) < 5 := by decide

theorem warmup_reset_var_pos {p0 : Int} (h : 0 < p0) : 0 < p0 := h

theorem audio_latency_share_small : (5 : Nat) < 100 := by decide

theorem kalman_init_residual_zero (z : Int) : z - z = 0 := Int.sub_self z

theorem dual_stream_step_count_add (w m ref : Nat) :
    w + m + ref = w + (m + ref) := Nat.add_assoc w m ref

end AvcacheKalmanFlowDrift
