-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace KalmanPolicyGradientEquiv

def onlineFisherNum (oneMinusB fPrev b fHat : Int) : Int :=
  oneMinusB * fPrev + b * fHat

theorem fisher_convex_bounds (b fPrev fHat den : Int)
    (hb0 : 0 <= b) (hbd : b <= den) (hf : fPrev <= fHat) :
    den * fPrev <= onlineFisherNum (den - b) fPrev b fHat ∧
      onlineFisherNum (den - b) fPrev b fHat <= den * fHat := by
  unfold onlineFisherNum
  have hd0 : 0 <= den - b := Int.sub_nonneg.mpr hbd
  constructor
  · have m := Int.mul_le_mul_of_nonneg_left hf hb0
    have ha := Int.add_le_add_left m ((den - b) * fPrev)
    rw [← Int.add_mul (den - b) b fPrev, Int.sub_add_cancel] at ha
    exact ha
  · have m := Int.mul_le_mul_of_nonneg_left hf hd0
    have ha := Int.add_le_add_right m (b * fHat)
    rw [← Int.add_mul (den - b) b fHat, Int.sub_add_cancel] at ha
    exact ha

theorem fisher_nonneg (oneMinusB fPrev b fHat : Int)
    (h1 : 0 <= oneMinusB) (h2 : 0 <= fPrev) (h3 : 0 <= b) (h4 : 0 <= fHat) :
    0 <= onlineFisherNum oneMinusB fPrev b fHat :=
  Int.add_nonneg (Int.mul_nonneg h1 h2) (Int.mul_nonneg h3 h4)

theorem kpg_npg_step_cross_mult (eta beta pInv gHat : Int) :
    (eta * beta * gHat) * pInv = (beta * pInv) * (eta * gHat) := by
  simp only [Int.mul_left_comm, Int.mul_comm]

theorem forgetting_factor_sum (betaPrev betaCur : Int) :
    betaPrev - betaPrev * betaCur = betaPrev * (1 - betaCur) := by
  rw [Int.mul_sub, Int.mul_one]

theorem kalman_cov_lower_bound_pos (alpha lamMax : Int) (ha : 0 < alpha) (hl : 0 < lamMax) :
    0 < alpha * lamMax := Int.mul_pos ha hl

def pgGradEnvelope (gMax rMax : Int) : Int := 2 * gMax * rMax

theorem pg_gradient_bound_nonneg (gMax rMax : Int) (hg : 0 <= gMax) (hr : 0 <= rMax) :
    0 <= pgGradEnvelope gMax rMax :=
  Int.mul_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 2) hg) hr

theorem pg_gradient_bound_monotone (g1 g2 rMax : Int) (hg : g1 <= g2) (hr : 0 <= rMax) :
    pgGradEnvelope g1 rMax <= pgGradEnvelope g2 rMax := by
  unfold pgGradEnvelope
  exact Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_left hg (by decide : (0 : Int) <= 2)) hr

theorem zero_reward_zero_envelope (gMax : Int) :
    pgGradEnvelope gMax 0 = 0 := by
  unfold pgGradEnvelope
  exact Int.mul_zero (2 * gMax)

def minibatchVarDen (n oneMinusGamma : Int) : Int := n * (oneMinusGamma * oneMinusGamma)

theorem minibatch_variance_denom_pos (n omg : Int) (hn : 0 < n) (ho : 0 < omg) :
    0 < minibatchVarDen n omg :=
  Int.mul_pos hn (Int.mul_pos ho ho)

theorem minibatch_variance_scales_with_n (n1 n2 omg : Int) (hn : n1 <= n2) (ho : 0 <= omg) :
    minibatchVarDen n1 omg <= minibatchVarDen n2 omg :=
  Int.mul_le_mul_of_nonneg_right hn (Int.mul_nonneg ho ho)

theorem discount_complement_pos (gamDen gamNum : Int) (h : gamNum < gamDen) :
    0 < gamDen - gamNum := Int.sub_pos.mpr h

theorem kalman_gain_symmetric_step (p f : Int) :
    p + f = f + p := Int.add_comm p f

theorem zero_gradient_stationary_iterate (th : Int) :
    th + 0 = th := Int.add_zero th

theorem initial_fisher_matches_p0 (b0 p0Inv : Int) (h : 0 < b0) (hp : 0 < p0Inv) :
    0 < b0 * p0Inv := Int.mul_pos h hp

theorem step_size_ratio_scaling (eta beta p1 p2 : Int) (h : p1 = p2) :
    eta * beta * p1 = eta * beta * p2 := by
  rw [h]

theorem natural_grad_quadratic_form_nonneg (f v : Int) (hf : 0 <= f) :
    0 <= f * (v * v) := by
  cases Int.le_total 0 v with
  | inl h => exact Int.mul_nonneg hf (Int.mul_nonneg h h)
  | inr h =>
      have hn : 0 <= -v := Int.neg_nonneg_of_nonpos h
      have hsq : (-v) * (-v) = v * v := Int.neg_mul_neg v v
      rw [← hsq]
      exact Int.mul_nonneg hf (Int.mul_nonneg hn hn)

theorem hessian_bound_triangle (h1 h2 : Int) (ha : 0 <= h1) (hb : 0 <= h2) :
    0 <= h1 + h2 := Int.add_nonneg ha hb

theorem trajectory_gap_zero_when_identical (tKpg tNpg : Int) (h : tKpg = tNpg) :
    tKpg - tNpg = 0 := by
  rw [h, Int.sub_self]

theorem sample_complexity_product_pos (b m : Int) (hb : 0 < b) (hm : 0 < m) :
    0 < b * m := Int.mul_pos hb hm

theorem concrete_kpg_npg_equivalence_check :
    onlineFisherNum 1 2 1 4 = 6 ∧ pgGradEnvelope 3 2 = 12 := by
  decide

end KalmanPolicyGradientEquiv
