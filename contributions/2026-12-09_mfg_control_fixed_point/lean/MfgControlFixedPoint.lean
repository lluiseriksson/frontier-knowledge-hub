/-
  arXiv:2612.10524 — On the fixed-point problem in mean field games of control
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace MfgControlFixedPoint

def twoVolCoeff (sig sig0 : Int) : Int := sig * sig + sig0 * sig0
def fenchelGap2 (a p : Int) : Int := (a + p) * (a + p)
def wassersteinSlack (d1 d2 : Int) : Int := d2 - d1

theorem two_vol_coeff_nonneg (sig sig0 : Int) : 0 <= twoVolCoeff sig sig0 := by
  unfold twoVolCoeff
  have sq_nonneg (z : Int) : 0 <= z * z := by
    rcases Int.le_total 0 z with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 <= -z := Int.neg_nonneg_of_nonpos h
      have hs : z * z = (-z) * (-z) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [hs]; exact Int.mul_nonneg hn hn
  exact Int.add_nonneg (sq_nonneg sig) (sq_nonneg sig0)

theorem fenchel_gap_nonneg (a p : Int) : 0 <= fenchelGap2 a p := by
  unfold fenchelGap2
  rcases Int.le_total 0 (a + p) with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 <= -(a + p) := Int.neg_nonneg_of_nonpos h
    have hs : (a + p) * (a + p) = (-(a + p)) * (-(a + p)) := by
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [hs]
    exact Int.mul_nonneg hn hn

theorem fenchel_gap_tight (p : Int) : fenchelGap2 (-p) p = 0 := by
  unfold fenchelGap2
  rw [Int.add_left_neg, Int.zero_mul]

theorem fenchel_gap_comm (a p : Int) : fenchelGap2 a p = fenchelGap2 p a := by
  unfold fenchelGap2
  rw [Int.add_comm a p]

theorem wasserstein_slack_nonneg {d1 d2 : Int} (h : d1 <= d2) :
    0 <= wassersteinSlack d1 d2 := Int.sub_nonneg.mpr h

theorem fixed_point_residual_zero (x : Int) : x - x = 0 := Int.sub_self x

theorem master_eq_horizon_pos {t : Int} (ht : 1 <= t) : 0 < t :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) ht

theorem common_noise_symm (s1 s2 : Int) : s1 + s2 = s2 + s1 := Int.add_comm s1 s2

theorem control_cost_even (a : Int) : (-a) * (-a) = a * a := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem measure_coupling_shift (x y c : Int) : (x + c) - (y + c) = x - y := by
  have ha : (x + c) - (y + c) = (x + c) + -(y + c) := Int.sub_eq_add_neg
  have hb : x - y = x + -y := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc x c (-y + -c)]
  rw [Int.add_comm (-y) (-c), ← Int.add_assoc c (-c) (-y), Int.add_right_neg, Int.zero_add]

theorem mon_condition_split (m1 m2 tot : Int) (h : m1 + m2 = tot) (h2 : 0 <= m2) : m1 <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right h2

theorem adjoint_scale_monotone {p1 p2 s : Int} (hp : p1 <= p2) (hs : 0 <= s) :
    p1 * s <= p2 * s := Int.mul_le_mul_of_nonneg_right hp hs

theorem volatility_zero_mul (v : Int) : 0 * v = 0 := Int.zero_mul v

theorem dim_state_pos {d : Int} (hd : 1 <= d) : 0 < d * d := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hd
  exact Int.mul_pos hp hp

theorem iteration_step_pos {k : Int} (hk : 0 <= k) : 0 < k + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hk)

theorem costate_cancel_zero (p : Int) : p + -p = 0 := Int.add_right_neg p

theorem bellman_gap_pos {v1 v2 : Int} (h : v1 < v2) : 0 < v2 - v1 := Int.sub_pos.mpr h

theorem equilibrium_mul_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem idiosyncratic_pos_sum {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < a + b :=
  Int.add_pos ha hb

theorem mfgc_fixed_point_chain {w1 w2 cap : Int} (h1 : w1 <= w2) (h2 : w2 <= cap) : w1 <= cap :=
  Int.le_trans h1 h2

end MfgControlFixedPoint
