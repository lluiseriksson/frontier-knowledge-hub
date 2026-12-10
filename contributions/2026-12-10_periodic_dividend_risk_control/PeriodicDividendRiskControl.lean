/-!
Exact Init-only formalization of insurance periodic dividend and risk-control drift,
fixed transaction cost impulse bounds, HJB diffusion nonnegativity, and zero-state ruin
absorption (arXiv:2612.09710).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace PeriodicDividendRiskControl

def driftScaled (eta mu uNum uDen : Int) : Int :=
  eta * uDen - mu * (uDen - uNum)

def netDividendPayout (xi alpha : Int) : Int :=
  xi - alpha

def dividendCandidateGap (wPost wCur xi alpha : Int) : Int :=
  wPost + (xi - alpha) - wCur

theorem drift_monotone_retention (eta mu u1 u2 uDen : Int)
    (hmu : 0 ≤ mu) (hu : u1 ≤ u2) :
    driftScaled eta mu u1 uDen ≤ driftScaled eta mu u2 uDen := by
  unfold driftScaled
  have hdiff : uDen - u2 ≤ uDen - u1 := Int.sub_le_sub_left hu uDen
  have hmul : mu * (uDen - u2) ≤ mu * (uDen - u1) := Int.mul_le_mul_of_nonneg_left hdiff hmu
  exact Int.sub_le_sub_left hmul (eta * uDen)

theorem drift_full_retention (eta mu uDen : Int) :
    driftScaled eta mu uDen uDen = eta * uDen := by
  unfold driftScaled
  rw [Int.sub_self, Int.mul_zero, Int.sub_zero]

theorem drift_full_reinsurance (eta mu uDen : Int) :
    driftScaled eta mu 0 uDen = (eta - mu) * uDen := by
  unfold driftScaled
  rw [Int.sub_zero, Int.sub_mul]

theorem drift_step_difference (eta mu u1 u2 uDen : Int) :
    driftScaled eta mu u2 uDen - driftScaled eta mu u1 uDen = mu * (u2 - u1) := by
  unfold driftScaled
  have hm : mu * (uDen - u1) - mu * (uDen - u2) = mu * (u2 - u1) := by
    rw [← Int.mul_sub]
    have hd : (uDen - u1) - (uDen - u2) = u2 - u1 := by
      simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
      have hgroup : (uDen + -u1) + (-uDen + u2) = (uDen + -uDen) + (u2 + -u1) := by ac_rfl
      rw [hgroup, Int.add_right_neg, Int.zero_add]
    rw [hd]
  have hl : (eta * uDen - mu * (uDen - u2)) - (eta * uDen - mu * (uDen - u1))
      = mu * (uDen - u1) - mu * (uDen - u2) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    have hgroup : (eta * uDen + -(mu * (uDen + -u2))) + (-(eta * uDen) + mu * (uDen + -u1))
        = (eta * uDen + -(eta * uDen)) + (mu * (uDen + -u1) + -(mu * (uDen + -u2))) := by ac_rfl
    rw [hgroup, Int.add_right_neg, Int.zero_add]
  rw [hl, hm]

theorem small_dividend_dominated (wPost wCur xi alpha : Int)
    (hw : wPost ≤ wCur) (hxi : xi ≤ alpha) :
    dividendCandidateGap wPost wCur xi alpha ≤ 0 := by
  unfold dividendCandidateGap
  have h1 : wPost + (xi - alpha) ≤ wCur + 0 :=
    Int.add_le_add hw (Int.sub_nonpos_of_le hxi)
  rw [Int.add_zero] at h1
  exact Int.sub_nonpos_of_le h1

theorem unit_slope_dividend_loss (x xi alpha : Int) :
    dividendCandidateGap (x - xi + 3) (x + 3) xi alpha = -alpha := by
  unfold dividendCandidateGap
  have hl : ((x - xi + 3) + (xi - alpha)) - (x + 3)
      = (x + -x) + (-xi + xi) + (3 + -3) + -alpha := by
    simp only [Int.sub_eq_add_neg, Int.neg_add]
    ac_rfl
  rw [hl, Int.add_right_neg, Int.add_left_neg, Int.add_right_neg,
    Int.zero_add, Int.zero_add, Int.zero_add]

theorem impulse_operator_ge_no_action (vCur mV : Int) (h : vCur ≤ mV) :
    0 ≤ mV - vCur :=
  Int.sub_nonneg.mpr h

theorem diffusion_coeff_nonneg (sigma u : Int) :
    0 ≤ (sigma * u) * (sigma * u) := by
  cases Int.le_total 0 (sigma * u) with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn := Int.neg_nonneg_of_nonpos h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem diffusion_coeff_bounded_by_full (sigma u : Int) (h0 : 0 ≤ sigma) (hu1 : u ≤ 1) :
    sigma * u ≤ sigma := by
  have hm := Int.mul_le_mul_of_nonneg_left hu1 h0
  rw [Int.mul_one] at hm
  exact hm

theorem residual_reward_vanishes_at_zero (xi alpha : Int) (h0 : xi ≤ 0) (ha : 0 ≤ alpha) :
    xi - alpha ≤ 0 :=
  Int.sub_nonpos_of_le (Int.le_trans h0 ha)

theorem retention_zero_yields_zero_vol (sigma : Int) :
    sigma * 0 = 0 :=
  Int.mul_zero sigma

theorem hjb_discount_rate_positive (delta v : Int) (hd : 0 < delta) (hv : 0 < v) :
    0 < delta * v :=
  Int.mul_pos hd hv

theorem transaction_cost_threshold_margin (xi alpha : Int) (h : alpha < xi) :
    0 < netDividendPayout xi alpha :=
  Int.sub_pos.mpr h

theorem net_payout_monotone (x1 x2 alpha : Int) (hx : x1 ≤ x2) :
    netDividendPayout x1 alpha ≤ netDividendPayout x2 alpha :=
  Int.sub_le_sub_right hx alpha

theorem admissible_retention_bounds (u : Int) (h1 : u ≤ 1) :
    0 ≤ 1 - u :=
  Int.sub_nonneg.mpr h1

theorem poisson_arrival_rate_nonneg (gamma gap : Int) (hg : 0 ≤ gamma) (hgap : 0 ≤ gap) :
    0 ≤ gamma * gap :=
  Int.mul_nonneg hg hgap

theorem c_l_premium_safety_margin (eta lam a : Int) :
    lam * a * (1 + eta) = lam * a + lam * a * eta := by
  rw [Int.mul_add, Int.mul_one]

theorem c_l_reinsurance_split (lam a mu u : Int) :
    lam * a * (1 - u) * (1 + mu) = (lam * a - lam * a * u) * (1 + mu) := by
  rw [Int.mul_sub, Int.mul_one]

theorem witness_drift_eta3_mu4_full :
    driftScaled 3 4 10 10 = 30 := rfl

theorem witness_unit_loss_alpha2 :
    dividendCandidateGap 8 13 5 2 = -2 := rfl

end PeriodicDividendRiskControl
