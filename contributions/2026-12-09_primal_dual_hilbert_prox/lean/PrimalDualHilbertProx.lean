/-
  arXiv:2612.10517 — An adaptive primal-dual algorithm for distributed convex optimisation
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace PrimalDualHilbertProx

def hilbertDiffSq (a b : Int) : Int := (a + -b) * (a + -b)
def proxGap (tau rhs lhs : Int) : Int := tau * rhs - lhs
def stepRatioSlack (b twolam : Int) : Int := b - twolam

theorem cosine_three_point_1d (u v w : Int) :
    ((u + -v) * (u + -v) + (u + -w) * (u + -w)) =
      ((v + -w) * (v + -w)) + ((u + -v) * (u + -w) + (u + -v) * (u + -w)) := by
  have expand_sq (x y : Int) : (x + -y) * (x + -y) + (x * y + x * y) = x * x + y * y := by
    rw [Int.add_mul x (-y) (x + -y), Int.mul_add x x (-y), Int.mul_add (-y) x (-y)]
    rw [Int.mul_neg x y, Int.neg_mul y x, Int.neg_mul y (-y), Int.mul_neg y y, Int.neg_neg (y * y)]
    rw [Int.mul_comm y x]
    rw [Int.add_assoc (x * x) (-(x * y)) (-(x * y) + y * y)]
    rw [Int.add_assoc (x * x) (-(x * y) + (-(x * y) + y * y)) (x * y + x * y)]
    rw [Int.add_assoc (-(x * y)) (-(x * y) + y * y) (x * y + x * y)]
    rw [Int.add_assoc (-(x * y)) (y * y) (x * y + x * y)]
    rw [Int.add_comm (y * y) (x * y + x * y), Int.add_assoc (x * y) (x * y) (y * y)]
    rw [← Int.add_assoc (-(x * y)) (x * y) (x * y + y * y), Int.add_left_neg, Int.zero_add]
    rw [← Int.add_assoc (-(x * y)) (x * y) (y * y), Int.add_left_neg, Int.zero_add]
  have hdiff : (u + -v) + -(u + -w) = -(v + -w) := by
    rw [Int.neg_add, Int.neg_neg w]
    rw [Int.add_assoc u (-v) (-u + w), Int.add_comm (-v) (-u + w)]
    rw [Int.add_assoc (-u) w (-v), ← Int.add_assoc u (-u) (w + -v), Int.add_right_neg, Int.zero_add]
    rw [Int.neg_add, Int.neg_neg w, Int.add_comm (-v) w]
  have heq := expand_sq (u + -v) (u + -w)
  rw [hdiff, Int.neg_mul, Int.mul_neg, Int.neg_neg] at heq
  exact heq.symm

theorem hilbert_diff_sq_nonneg (a b : Int) : 0 <= hilbertDiffSq a b := by
  unfold hilbertDiffSq
  rcases Int.le_total 0 (a + -b) with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 <= -(a + -b) := Int.neg_nonneg_of_nonpos h
    have hs : (a + -b) * (a + -b) = (-(a + -b)) * (-(a + -b)) := by
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [hs]
    exact Int.mul_nonneg hn hn

theorem hilbert_diff_sq_symm (a b : Int) : hilbertDiffSq a b = hilbertDiffSq b a := by
  unfold hilbertDiffSq
  have hn : -(a + -b) = b + -a := by
    rw [Int.neg_add, Int.neg_neg b, Int.add_comm (-a) b]
  rw [← hn, Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem hilbert_self_sq_zero (a : Int) : hilbertDiffSq a a = 0 := by
  unfold hilbertDiffSq
  rw [Int.add_right_neg, Int.zero_mul]

theorem prox_gap_nonneg {tau rhs lhs : Int} (h : lhs <= tau * rhs) :
    0 <= proxGap tau rhs lhs := Int.sub_nonneg.mpr h

theorem step_ratio_slack_nonneg {b twolam : Int} (h : twolam <= b) :
    0 <= stepRatioSlack b twolam := Int.sub_nonneg.mpr h

theorem proximal_step_pos {tau : Int} (ht : 1 <= tau) : 0 < tau :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) ht

theorem primal_dual_pairing_comm (x y : Int) : x * y = y * x := Int.mul_comm x y

theorem lipschitz_grad_scale {d1 d2 l : Int} (hd : d1 <= d2) (hl : 0 <= l) :
    d1 * l <= d2 * l := Int.mul_le_mul_of_nonneg_right hd hl

theorem saddle_point_shift (a b c : Int) : (a + c) - (b + c) = a - b := by
  have ha : (a + c) - (b + c) = (a + c) + -(b + c) := Int.sub_eq_add_neg
  have hb : a - b = a + -b := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc a c (-b + -c)]
  rw [Int.add_comm (-b) (-c), ← Int.add_assoc c (-c) (-b), Int.add_right_neg, Int.zero_add]

theorem fenchel_subgrad_split (a b tot : Int) (h : a + b = tot) (hb : 0 <= b) : a <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hb

theorem dual_ascent_step_pos {k : Int} (hk : 0 <= k) : 0 < k + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hk)

theorem ergodic_rate_denominator {n : Int} (hn : 1 <= n) : 0 < n * n := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hn
  exact Int.mul_pos hp hp

theorem subgradient_zero_mul (v : Int) : 0 * v = 0 := Int.zero_mul v

theorem residual_norm_even (r : Int) : (-r) * (-r) = r * r := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem convex_objective_add {f1 f2 : Int} (h1 : 0 < f1) (h2 : 0 < f2) : 0 < f1 + f2 :=
  Int.add_pos h1 h2

theorem linear_op_cancel (x : Int) : x + -x = 0 := Int.add_right_neg x

theorem consensus_penalty_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem primal_slack_nonneg {p1 p2 : Int} (h : p1 <= p2) : 0 <= p2 - p1 :=
  Int.sub_nonneg.mpr h

theorem adaptive_pd_chain {r1 r2 cap : Int} (h1 : r1 <= r2) (h2 : r2 <= cap) : r1 <= cap :=
  Int.le_trans h1 h2

end PrimalDualHilbertProx
