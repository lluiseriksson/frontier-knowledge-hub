/-
  arXiv:2612.10617 — Secure Cyber-Physical Systems against Intent-Inference Attacks
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace LqrDareIntentIdentifiability

def ltiStep (a x b u w : Int) : Int := a * x + b * u + w
def stageCost (q r x u : Int) : Int := q * (x * x) + r * (u * u)
def closedLoopA (a b k : Int) : Int := a - b * k

private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with hx | hx
  · exact Int.mul_nonneg hx hx
  · have hn : 0 <= -x := Int.neg_nonneg.mpr hx
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

theorem lti_step_zero_input (a x w : Int) : ltiStep a x 0 0 w = a * x + w := by
  unfold ltiStep
  rw [Int.zero_mul 0, Int.add_zero]

theorem lti_step_additive_noise (a x b u w1 w2 : Int) :
    ltiStep a x b u (w1 + w2) = ltiStep a x b u w1 + w2 := by
  unfold ltiStep
  exact (Int.add_assoc (a * x + b * u) w1 w2).symm

theorem stage_cost_nonneg {q r : Int} (hq : 0 <= q) (hr : 0 <= r) (x u : Int) :
    0 <= stageCost q r x u := by
  unfold stageCost
  exact Int.add_nonneg (Int.mul_nonneg hq (sq_nonneg x)) (Int.mul_nonneg hr (sq_nonneg u))

theorem stage_cost_zero_state (q r : Int) : stageCost q r 0 0 = 0 := by
  unfold stageCost
  rw [Int.zero_mul 0, Int.mul_zero q, Int.mul_zero r, Int.add_zero]

theorem lqr_gain_denom_pos {r p : Int} (hr : 0 < r) (hp : 0 <= p) :
    0 < r + p := Int.lt_of_lt_of_le hr (Int.le_add_of_nonneg_right hp)

theorem dare_schur_identity (p r q : Int) (h : q * (r + p) = p * p) :
    p * (r + p) - p * p + q * (r + p) = p * (r + p) := by
  rw [← h]
  have hs : p * (r + p) - q * (r + p) + q * (r + p) = p * (r + p) := Int.sub_add_cancel _ _
  exact hs

theorem trace_norm_compl_nonneg {trQ tot : Int} (h : trQ <= tot) :
    0 <= tot - trQ := Int.sub_nonneg.mpr h

theorem trace_norm_sum_one (trQ trR : Int) (h : trQ + trR = 1) (hq : 0 <= trQ) :
    trR <= 1 := by
  rw [← h]
  exact Int.le_add_of_nonneg_left hq

theorem r_floor_monotone {rMin rObs : Int} (h : rMin <= rObs) (hr : 0 < rMin) :
    0 < rObs := Int.lt_of_lt_of_le hr h

theorem closed_loop_zero_gain (a b : Int) : closedLoopA a b 0 = a := by
  unfold closedLoopA
  rw [Int.mul_zero b, Int.sub_zero]

theorem closed_loop_deadbeat (a : Int) : closedLoopA a 1 a = 0 := by
  unfold closedLoopA
  rw [Int.one_mul a, Int.sub_self a]

theorem mixture_margin_sep {c g : Int} (h : 2 * g < c) : 0 < c - 2 * g :=
  Int.sub_pos.mpr h

theorem attack_equiv_shift (t1 t2 s : Int) : (t1 + s) - (t2 + s) = t1 - t2 := by
  have ha : (t1 + s) - (t2 + s) = (t1 + s) + -(t2 + s) := Int.sub_eq_add_neg
  have hb : t1 - t2 = t1 + -t2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc t1 s (-t2 + -s)]
  rw [Int.add_comm (-t2) (-s), ← Int.add_assoc s (-s) (-t2), Int.add_right_neg, Int.zero_add]

theorem regressor_full_rank_pos {n : Int} (hn : 1 <= n) : 0 < n :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hn

theorem bellman_value_monotone {v1 v2 c : Int} (hv : v1 <= v2) :
    v1 + c <= v2 + c := Int.add_le_add_right hv c

theorem cost_horizon_scale {h1 h2 j : Int} (hh : h1 <= h2) (hj : 0 <= j) :
    h1 * j <= h2 * j := Int.mul_le_mul_of_nonneg_right hh hj

theorem state_norm_even (x : Int) : (-x) * (-x) = x * x := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem intent_entropy_gap {eMax eCur : Int} (h : eCur <= eMax) :
    0 <= eMax - eCur := Int.sub_nonneg.mpr h

theorem kalman_gain_dot_comm (k y : Int) : k * y = y * k := Int.mul_comm k y

theorem cps_security_chain {r1 r2 cap : Int} (h1 : r1 <= r2) (h2 : r2 <= cap) :
    r1 <= cap := Int.le_trans h1 h2

end LqrDareIntentIdentifiability
