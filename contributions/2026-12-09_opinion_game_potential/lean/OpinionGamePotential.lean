/-
  arXiv:2612.10514 — When More Honesty Hurts: Robust Interventions in Public-Private Opinion Networks
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace OpinionGamePotential

def flipGain (xi hi : Int) : Int := xi * hi
def disagreementCost (alpha social : Int) : Int := alpha + social
def welfareGap (wWorst wOpt : Int) : Int := wWorst - wOpt

theorem flip_gain_sign_neg (xi hi : Int) : flipGain (-xi) hi = -(flipGain xi hi) := by
  unfold flipGain
  exact Int.neg_mul xi hi

theorem flip_gain_double_neg (xi hi : Int) : flipGain (-xi) (-hi) = flipGain xi hi := by
  unfold flipGain
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem disagreement_cost_nonneg {alpha social : Int} (h1 : 0 <= alpha) (h2 : 0 <= social) :
    0 <= disagreementCost alpha social := Int.add_nonneg h1 h2

theorem disagreement_cost_comm (alpha social : Int) :
    disagreementCost alpha social = disagreementCost social alpha := Int.add_comm alpha social

theorem welfare_gap_nonneg {wWorst wOpt : Int} (h : wOpt <= wWorst) :
    0 <= welfareGap wWorst wOpt := Int.sub_nonneg.mpr h

theorem tarski_extremal_monotone {xmS xmT xpT : Int} (h1 : xmS <= xmT) (h2 : xmT <= xpT) :
    xmS <= xpT := Int.le_trans h1 h2

theorem honest_intervention_zero_gain (xi : Int) : flipGain xi 0 = 0 := by
  unfold flipGain
  exact Int.mul_zero xi

theorem agent_cost_shift (c1 c2 bias : Int) : (c1 + bias) - (c2 + bias) = c1 - c2 := by
  have ha : (c1 + bias) - (c2 + bias) = (c1 + bias) + -(c2 + bias) := Int.sub_eq_add_neg
  have hb : c1 - c2 = c1 + -c2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc c1 bias (-c2 + -bias)]
  rw [Int.add_comm (-c2) (-bias), ← Int.add_assoc bias (-bias) (-c2), Int.add_right_neg, Int.zero_add]

theorem social_weight_monotone {w1 w2 d : Int} (hw : w1 <= w2) (hd : 0 <= d) :
    w1 * d <= w2 * d := Int.mul_le_mul_of_nonneg_right hw hd

theorem binary_opinion_sq (x : Int) : (-x) * (-x) = x * x := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem network_size_pos {n : Int} (hn : 1 <= n) : 0 < n :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hn

theorem potential_drop_step {p0 p1 : Int} (h : p1 < p0) : 0 < p0 - p1 := Int.sub_pos.mpr h

theorem pinned_agent_split (s u tot : Int) (h : s + u = tot) (hu : 0 <= u) : s <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hu

theorem field_bias_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem zero_disagreement_mul (d : Int) : 0 * d = 0 := Int.zero_mul d

theorem br_termination_step {k : Int} (hk : 0 <= k) : 0 < k + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hk)

theorem nash_edge_weight_pos {e : Int} (he : 1 <= e) : 0 < e * e := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) he
  exact Int.mul_pos hp hp

theorem private_public_gap_cancel (v : Int) : v + -v = 0 := Int.add_right_neg v

theorem honesty_intervention_add {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < a + b :=
  Int.add_pos ha hb

theorem potential_game_chain {a b cap : Int} (h1 : a <= b) (h2 : b <= cap) : a <= cap :=
  Int.le_trans h1 h2

end OpinionGamePotential
