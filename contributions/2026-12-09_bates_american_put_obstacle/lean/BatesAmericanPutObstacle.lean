-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace BatesAmericanPutObstacle

def lcpMin (a b : Int) : Int := if a < b then a else b

theorem lcp_min_zero_of_hold (v g : Int) (h : 0 <= v - g) :
    lcpMin 0 (v - g) = 0 := by
  unfold lcpMin
  split
  case isTrue _ => rfl
  case isFalse hn =>
    have hge : v - g <= 0 := Int.not_lt.mp hn
    exact Int.le_antisymm hge h

theorem lcp_min_zero_of_exercise (negLv : Int) (h : 0 <= negLv) :
    lcpMin negLv 0 = 0 := by
  unfold lcpMin
  split
  case isTrue hlt => exact False.elim ((Int.not_lt.mpr h) hlt)
  case isFalse _ => rfl

theorem american_value_ge_payoff (v g : Int) (h : 0 <= v - g) :
    g <= v := Int.sub_nonneg.mp h

def fellerMargin (kappa theta sig : Int) : Int := 2 * kappa * theta - sig * sig

theorem feller_positivity_nonneg (kappa theta sig : Int) (h : sig * sig <= 2 * kappa * theta) :
    0 <= fellerMargin kappa theta sig := Int.sub_nonneg.mpr h

theorem feller_monotone_in_kappa (k1 k2 theta sig : Int) (hk : k1 <= k2) (ht : 0 <= theta) :
    fellerMargin k1 theta sig <= fellerMargin k2 theta sig := by
  unfold fellerMargin
  have hm := Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_left hk (by decide : (0 : Int) <= 2)) ht
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_right hm (-(sig * sig))

def jumpRateSlack (r lam jMean : Int) : Int := r - lam * jMean

theorem jump_no_arbitrage_nonneg (r lam jMean : Int) (h : lam * jMean <= r) :
    0 <= jumpRateSlack r lam jMean := Int.sub_nonneg.mpr h

theorem zero_jump_intensity_exact (r jMean : Int) :
    jumpRateSlack r 0 jMean = r := by
  unfold jumpRateSlack
  rw [Int.zero_mul, Int.sub_zero]

def putPayoff (strike s : Int) : Int :=
  if 0 < strike - s then strike - s else 0

theorem put_payoff_nonneg (strike s : Int) :
    0 <= putPayoff strike s := by
  unfold putPayoff
  split
  case isTrue h => exact Int.le_of_lt h
  case isFalse _ => exact Int.le_refl 0

theorem put_payoff_at_zero_spot (strike : Int) (h : 0 <= strike) :
    putPayoff strike 0 = strike := by
  unfold putPayoff
  rw [Int.sub_zero]
  split
  · rfl
  case isFalse hn =>
    have hle := Int.not_lt.mp hn
    exact (Int.le_antisymm hle h).symm

theorem put_payoff_above_strike (strike s : Int) (h : strike <= s) :
    putPayoff strike s = 0 := by
  unfold putPayoff
  have hle : strike - s <= 0 := by
    rw [Int.sub_eq_add_neg]
    have ha := Int.add_le_add_right h (-s)
    rw [Int.add_right_neg] at ha
    exact ha
  split
  case isTrue hlt => exact False.elim ((Int.not_lt.mpr hle) hlt)
  case isFalse _ => rfl

def penaltyTerm (rho g v : Int) : Int :=
  if v < g then rho * (g - v) else 0

theorem penalty_vanishes_above_payoff (rho g v : Int) (h : g <= v) :
    penaltyTerm rho g v = 0 := by
  unfold penaltyTerm
  split
  case isTrue hlt => exact False.elim ((Int.not_lt.mpr h) hlt)
  case isFalse _ => rfl

theorem penalty_nonneg (rho g v : Int) (hr : 0 <= rho) :
    0 <= penaltyTerm rho g v := by
  unfold penaltyTerm
  split
  case isTrue hlt => exact Int.mul_nonneg hr (Int.le_of_lt (Int.sub_pos.mpr hlt))
  case isFalse _ => exact Int.le_refl 0

def mMatrixDiag (diag offDiag : Int) : Int := diag - offDiag

theorem m_matrix_diagonally_dominant (diag offDiag : Int) (h : offDiag <= diag) :
    0 <= mMatrixDiag diag offDiag := Int.sub_nonneg.mpr h

theorem imex_splitting_sum (explicit implicit : Int) :
    (explicit + implicit) - implicit = explicit := Int.add_sub_cancel explicit implicit

theorem corr_cs_bound_sq (rho : Int) (hr1 : -1 <= rho) (hr2 : rho <= 1) :
    rho * rho <= 1 := by
  cases Int.le_total 0 rho with
  | inl h0 =>
      have m := Int.mul_le_mul_of_nonneg_left hr2 h0
      rw [Int.mul_one] at m
      exact Int.le_trans m hr2
  | inr h0 =>
      have hn : 0 <= -rho := Int.neg_nonneg_of_nonpos h0
      have h1 : -rho <= 1 := by
        have hneg := Int.neg_le_neg hr1
        rw [Int.neg_neg] at hneg
        exact hneg
      have m := Int.mul_le_mul_of_nonneg_left h1 hn
      rw [Int.mul_one, Int.neg_mul_neg] at m
      exact Int.le_trans m h1

theorem heston_local_operator_linear (a1 a2 b1 b2 : Int) :
    (a1 + a2) + (b1 + b2) = (a1 + b1) + (a2 + b2) := by
  simp only [Int.add_assoc, Int.add_left_comm]

theorem variance_diffusion_factor (sig v : Int) (hv : 0 <= v) :
    0 <= sig * sig * v := by
  have sq_nonneg : ∀ t : Int, 0 <= t * t := by
    intro t
    cases Int.le_total 0 t with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
        have hn : 0 <= -t := Int.neg_nonneg_of_nonpos h
        have hsq : (-t) * (-t) = t * t := Int.neg_mul_neg t t
        rw [← hsq]
        exact Int.mul_nonneg hn hn
  exact Int.mul_nonneg (sq_nonneg sig) hv

theorem option_time_step_pos (dt n : Int) (hdt : 0 < dt) (hn : 0 < n) :
    0 < dt * n := Int.mul_pos hdt hn

theorem complementarity_product_zero_left (a : Int) : 0 * a = 0 := Int.zero_mul a

theorem concrete_bates_feller_and_jump :
    fellerMargin 2 1 1 = 3 ∧ jumpRateSlack 5 1 2 = 3 := by
  decide

end BatesAmericanPutObstacle
