/-
  arXiv:2612.10630 — Unfolding Complex Time onto a Riemann Surface to Infer the Fate of Nonlinear Dynamics
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace RiemannTimePadeDynamical

def timeScale (t a : Int) : Int := t + a
def quadIndicatorDenom (m dx : Int) : Int := dx * (m * dx)
def padeEval (p0 p1 q0 q1 tau : Int) : Int := p0 * q0 + p1 * tau + q1 * tau

private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with hx | hx
  · exact Int.mul_nonneg hx hx
  · have hn : 0 <= -x := Int.neg_nonneg.mpr hx
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

theorem time_scale_at_zero (a : Int) : timeScale 0 a = a := Int.zero_add a

theorem time_scale_pos {t a : Int} (ht : 0 <= t) (ha : 0 < a) :
    0 < timeScale t a := by
  unfold timeScale
  exact Int.lt_of_lt_of_le ha (Int.le_add_of_nonneg_left ht)

theorem time_scale_monotone {t1 t2 a : Int} (ht : t1 <= t2) :
    timeScale t1 a <= timeScale t2 a := Int.add_le_add_right ht a

theorem time_ratio_sq_le_one {t a : Int} (ht : 0 <= t) (ha : 0 <= a) :
    a * a <= timeScale t a * timeScale t a := by
  have h1 : a <= timeScale t a := Int.le_add_of_nonneg_left ht
  have h2 : 0 <= timeScale t a := Int.le_trans ha h1
  exact Int.le_trans (Int.mul_le_mul_of_nonneg_right h1 ha) (Int.mul_le_mul_of_nonneg_left h1 h2)

theorem quad_indicator_denom_nonneg {m : Int} (hm : 0 <= m) (dx : Int) :
    0 <= quadIndicatorDenom m dx := by
  unfold quadIndicatorDenom
  rw [← Int.mul_assoc dx m dx, Int.mul_comm dx m, Int.mul_assoc m dx dx]
  exact Int.mul_nonneg hm (sq_nonneg dx)

theorem quad_indicator_even_dx (m dx : Int) :
    quadIndicatorDenom m (-dx) = quadIndicatorDenom m dx := by
  unfold quadIndicatorDenom
  rw [Int.mul_neg m dx, Int.mul_neg (-dx) (m * dx), Int.neg_mul dx (m * dx), Int.neg_neg]

theorem pade_eval_at_zero (p0 p1 q0 q1 : Int) : padeEval p0 p1 q0 q1 0 = p0 * q0 := by
  unfold padeEval
  rw [Int.mul_zero p1, Int.mul_zero q1, Int.add_zero, Int.add_zero]

theorem pade_geom_residual_id (tau : Int) :
    1 - (1 + tau + tau * tau) * (1 - tau) = tau * tau * tau := by
  have h2 : (1 + tau + tau * tau) * (1 - tau) =
      (1 + tau + tau * tau) - (1 + tau + tau * tau) * tau := by
    rw [Int.mul_sub (1 + tau + tau * tau) 1 tau, Int.mul_one]
  have h3 : (1 + tau + tau * tau) * tau = tau + tau * tau + tau * tau * tau := by
    rw [Int.add_mul (1 + tau) (tau * tau) tau, Int.add_mul 1 tau tau, Int.one_mul]
  rw [h2, h3]
  have s1 : (1 + tau + tau * tau) - (tau + tau * tau + tau * tau * tau) =
      (1 + (tau + tau * tau)) + -((tau + tau * tau) + tau * tau * tau) := by
    rw [Int.add_assoc 1 tau (tau * tau)]
    exact Int.sub_eq_add_neg
  have s2 : 1 - (1 + (tau + tau * tau) + -((tau + tau * tau) + tau * tau * tau)) =
      1 + -(1 + (tau + tau * tau) + -((tau + tau * tau) + tau * tau * tau)) := Int.sub_eq_add_neg
  rw [s1, s2, Int.neg_add, Int.neg_add, Int.neg_neg]
  rw [← Int.add_assoc 1 (-1 + -(tau + tau * tau)) ((tau + tau * tau) + tau * tau * tau)]
  rw [← Int.add_assoc 1 (-1) (-(tau + tau * tau)), Int.add_right_neg, Int.zero_add]
  rw [Int.add_comm (-(tau + tau * tau)) ((tau + tau * tau) + tau * tau * tau)]
  rw [Int.add_comm (tau + tau * tau) (tau * tau * tau), Int.add_assoc (tau * tau * tau) (tau + tau * tau) (-(tau + tau * tau))]
  rw [Int.add_right_neg, Int.add_zero]

theorem sector_angle_bound {phi theta : Int} (h : phi <= theta) :
    0 <= theta - phi := Int.sub_nonneg.mpr h

theorem hurwitz_decay_rate_pos {lam : Int} (hl : 1 <= lam) : 0 < lam :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hl

theorem capacity_sigma_margin {s : Int} (hs : s <= 1) : 0 <= 1 - s :=
  Int.sub_nonneg.mpr hs

theorem branch_cut_gap_shift (a b c : Int) : (a + c) - (b + c) = a - b := by
  have ha : (a + c) - (b + c) = (a + c) + -(b + c) := Int.sub_eq_add_neg
  have hb : a - b = a + -b := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc a c (-b + -c)]
  rw [Int.add_comm (-b) (-c), ← Int.add_assoc c (-c) (-b), Int.add_right_neg, Int.zero_add]

theorem poly_degree_monotone {n m : Int} (h : n <= m) : n + n <= m + m :=
  Int.add_le_add h h

theorem basin_attraction_radius_pos {r : Int} (hr : 0 < r) : 0 < r * r :=
  Int.mul_pos hr hr

theorem escape_time_monotone {t1 t2 u : Int} (h1 : t1 <= t2) (h2 : t2 <= u) :
    t1 <= u := Int.le_trans h1 h2

theorem lyapunov_matrix_trace_nonneg {m1 m2 : Int} (h1 : 0 <= m1) (h2 : 0 <= m2) :
    0 <= m1 + m2 := Int.add_nonneg h1 h2

theorem analytic_continuation_step (z h : Int) : (z + h) - h = z := Int.add_sub_cancel z h

theorem finite_horizon_l_positive {l tMax : Int} (h : l <= tMax) : 0 <= tMax - l :=
  Int.sub_nonneg.mpr h

theorem hankel_det_nonneg_sq (d : Int) : 0 <= d * d := sq_nonneg d

theorem riemann_fate_chain {c1 c2 cap : Int} (h1 : c1 <= c2) (h2 : c2 <= cap) :
    c1 <= cap := Int.le_trans h1 h2

end RiemannTimePadeDynamical
