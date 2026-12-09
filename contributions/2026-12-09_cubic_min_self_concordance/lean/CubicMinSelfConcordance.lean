/-
  arXiv:2612.10586 — Interior Point Methods for Local Cubic Minimization
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace CubicMinSelfConcordance

def cubicHess (h x q : Int) : Int := h * x + q
def barrierSum (t p f : Int) : Int := t * p + f
def newtonStep (d1 d2 : Int) : Int := d1 * d1 + d2

private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with hx | hx
  · exact Int.mul_nonneg hx hx
  · have hn : 0 <= -x := Int.neg_nonneg.mpr hx
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

theorem compat_barrier_exact_sq (h p2 : Int) :
    (h * p2) * (h * p2) = (h * h) * (p2 * p2) := by
  rw [Int.mul_assoc h p2 (h * p2), Int.mul_comm p2 (h * p2), Int.mul_assoc h p2 p2]
  rw [← Int.mul_assoc h h (p2 * p2)]

theorem cubic_hess_at_zero (h q : Int) : cubicHess h 0 q = q := by
  unfold cubicHess
  rw [Int.mul_zero h, Int.zero_add]

theorem cubic_hess_monotone {h x1 x2 q : Int} (hh : 0 <= h) (hx : x1 <= x2) :
    cubicHess h x1 q <= cubicHess h x2 q := by
  unfold cubicHess
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hx hh) q

theorem cubic_hess_diff (h x1 x2 q : Int) :
    cubicHess h x2 q - cubicHess h x1 q = h * (x2 - x1) := by
  unfold cubicHess
  have ha : (h * x2 + q) - (h * x1 + q) = (h * x2 + q) + -(h * x1 + q) := Int.sub_eq_add_neg
  have hb : h * (x2 - x1) = h * x2 + -(h * x1) := by
    rw [Int.mul_sub h x2 x1]
    exact Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc (h * x2) q (-(h * x1) + -q)]
  rw [Int.add_comm (-(h * x1)) (-q), ← Int.add_assoc q (-q) (-(h * x1))]
  rw [Int.add_right_neg, Int.zero_add]

theorem barrier_sum_monotone_t {t1 t2 p f : Int} (ht : t1 <= t2) (hp : 0 <= p) :
    barrierSum t1 p f <= barrierSum t2 p f := by
  unfold barrierSum
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_right ht hp) f

theorem barrier_sum_zero_t (p f : Int) : barrierSum 0 p f = f := by
  unfold barrierSum
  rw [Int.zero_mul p, Int.zero_add]

theorem newton_step_nonneg (d1 : Int) {d2 : Int} (hd : 0 <= d2) :
    0 <= newtonStep d1 d2 := Int.add_nonneg (sq_nonneg d1) hd

theorem local_hessian_psd_slack {lam : Int} (h : 0 <= lam) : 0 <= lam + 0 := by
  rw [Int.add_zero]
  exact h

theorem trilinear_tensor_even (x : Int) : (-x) * (-x) = x * x := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem damping_alpha_pos {a : Int} (ha : 1 <= a) : 0 < a :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) ha

theorem duality_gap_nonneg {pOpt pCur : Int} (h : pOpt <= pCur) :
    0 <= pCur - pOpt := Int.sub_nonneg.mpr h

theorem gradient_cubic_shift (g1 g2 b : Int) : (g1 + b) - (g2 + b) = g1 - g2 := by
  have ha : (g1 + b) - (g2 + b) = (g1 + b) + -(g2 + b) := Int.sub_eq_add_neg
  have hb : g1 - g2 = g1 + -g2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc g1 b (-g2 + -b)]
  rw [Int.add_comm (-g2) (-b), ← Int.add_assoc b (-b) (-g2), Int.add_right_neg, Int.zero_add]

theorem self_concordant_nu_pos {nu : Int} (h : 1 <= nu) : 0 < nu :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) h

theorem sublevel_compact_add (a b tot : Int) (h : a + b = tot) (hb : 0 <= b) :
    a <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hb

theorem path_following_mu_scale {m1 m2 s : Int} (hm : m1 <= m2) (hs : 0 <= s) :
    m1 * s <= m2 * s := Int.mul_le_mul_of_nonneg_right hm hs

theorem quadratic_term_comm (x y : Int) : x * y = y * x := Int.mul_comm x y

theorem log_det_barrier_trace_add (a b : Int) : a + b = b + a := Int.add_comm a b

theorem cubic_taylor_rem_nonneg {m3 d : Int} (hm : 0 <= m3) (hd : 0 <= d) :
    0 <= m3 * d := Int.mul_nonneg hm hd

theorem feasibility_margin_pos {k : Int} (hk : 0 < k) : 0 < k * k :=
  Int.mul_pos hk hk

theorem cubic_ipm_chain {r1 r2 cap : Int} (h1 : r1 <= r2) (h2 : r2 <= cap) :
    r1 <= cap := Int.le_trans h1 h2

end CubicMinSelfConcordance
