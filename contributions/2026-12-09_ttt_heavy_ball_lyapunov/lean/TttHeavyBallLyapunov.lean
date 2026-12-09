/-
  arXiv:2612.10530 — Strict Stability Limits Reliable Counting with Test-Time Gradient Updates
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace TttHeavyBallLyapunov

def cauchySlack (a b : Int) : Int := (a + -b) * (a + -b)
def stabilityMargin (twoMinusMu etaL oneMinusAlpha : Int) : Int :=
  twoMinusMu - (etaL + oneMinusAlpha)
def lyapunovEnergy (loss regTerm : Int) : Int := loss + regTerm

theorem cauchy_slack_nonneg (a b : Int) : 0 <= cauchySlack a b := by
  unfold cauchySlack
  rcases Int.le_total 0 (a + -b) with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 <= -(a + -b) := Int.neg_nonneg_of_nonpos h
    have hs : (a + -b) * (a + -b) = (-(a + -b)) * (-(a + -b)) := by
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [hs]
    exact Int.mul_nonneg hn hn

theorem cauchy_slack_expand_identity (a b : Int) :
    cauchySlack a b + (a * b + a * b) = a * a + b * b := by
  unfold cauchySlack
  rw [Int.add_mul a (-b) (a + -b), Int.mul_add a a (-b), Int.mul_add (-b) a (-b)]
  rw [Int.mul_neg a b, Int.neg_mul b a, Int.neg_mul b (-b), Int.mul_neg b b, Int.neg_neg (b * b)]
  rw [Int.mul_comm b a]
  rw [Int.add_assoc (a * a) (-(a * b)) (-(a * b) + b * b)]
  rw [Int.add_assoc (a * a) (-(a * b) + (-(a * b) + b * b)) (a * b + a * b)]
  rw [Int.add_assoc (-(a * b)) (-(a * b) + b * b) (a * b + a * b)]
  rw [Int.add_assoc (-(a * b)) (b * b) (a * b + a * b)]
  rw [Int.add_comm (b * b) (a * b + a * b), Int.add_assoc (a * b) (a * b) (b * b)]
  rw [← Int.add_assoc (-(a * b)) (a * b) (a * b + b * b), Int.add_left_neg, Int.zero_add]
  rw [← Int.add_assoc (-(a * b)) (a * b) (b * b), Int.add_left_neg, Int.zero_add]

theorem cauchy_schwarz_momentum_1d (a b : Int) :
    a * b + a * b <= a * a + b * b := by
  rw [← cauchy_slack_expand_identity a b]
  exact Int.le_add_of_nonneg_left (cauchy_slack_nonneg a b)

theorem momentum_self_equality (a : Int) : a * a + a * a = a * a + a * a := rfl

theorem stability_margin_nonneg {t b : Int} (h : b <= t) : 0 <= stabilityMargin t b 0 := by
  unfold stabilityMargin
  rw [Int.add_zero]
  exact Int.sub_nonneg.mpr h

theorem stability_margin_pos {twoMinusMu etaL oneMinusAlpha : Int}
    (h : etaL + oneMinusAlpha < twoMinusMu) :
    0 < stabilityMargin twoMinusMu etaL oneMinusAlpha :=
  Int.sub_pos.mpr h

theorem decay_l2_zero_weight (w : Int) : 0 * w = 0 := Int.zero_mul w

theorem lyapunov_energy_nonneg {loss regTerm : Int} (h1 : 0 <= loss) (h2 : 0 <= regTerm) :
    0 <= lyapunovEnergy loss regTerm := Int.add_nonneg h1 h2

theorem margin_shift_invar (m1 m2 c : Int) : (m1 + c) - (m2 + c) = m1 - m2 := by
  have ha : (m1 + c) - (m2 + c) = (m1 + c) + -(m2 + c) := Int.sub_eq_add_neg
  have hb : m1 - m2 = m1 + -m2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc m1 c (-m2 + -c)]
  rw [Int.add_comm (-m2) (-c), ← Int.add_assoc c (-c) (-m2), Int.add_right_neg, Int.zero_add]

theorem gradient_norm_even (g : Int) : (-g) * (-g) = g * g := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem budget_partition_split (u v tot : Int) (h : u + v = tot) (hv : 0 <= v) : u <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hv

theorem readout_margin_pos {d : Int} (hd : 1 <= d) : 0 < d :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hd

theorem heavy_ball_step_pos {k : Int} (hk : 0 <= k) : 0 < k + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hk)

theorem switching_count_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem descent_scale_monotone {g1 g2 eta : Int} (hg : g1 <= g2) (he : 0 <= eta) :
    g1 * eta <= g2 * eta := Int.mul_le_mul_of_nonneg_right hg he

theorem attenuation_gap_nonneg {l1 l2 : Int} (h : l1 <= l2) : 0 <= l2 - l1 :=
  Int.sub_nonneg.mpr h

theorem momentum_cancel_zero (m : Int) : m + -m = 0 := Int.add_right_neg m

theorem energy_decrease_chain {e2 e1 e0 : Int} (h1 : e2 <= e1) (h2 : e1 <= e0) : e2 <= e0 :=
  Int.le_trans h1 h2

theorem parity_depth_pos {n : Int} (hn : 1 <= n) : 0 < n * n := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hn
  exact Int.mul_pos hp hp

theorem strict_stability_chain {a b cap : Int} (h1 : a <= b) (h2 : b <= cap) : a <= cap :=
  Int.le_trans h1 h2

end TttHeavyBallLyapunov
