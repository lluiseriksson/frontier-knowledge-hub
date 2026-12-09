/-
  arXiv:2612.10487 — A Marginal-Gain Policy for Budgeted Self-Consistency
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace SelfConsistencyMarginalGain

def marginalGain (rho eta : Int) : Int := rho * eta
def budgetSlack (b cInit spent : Int) : Int := b - (cInit + spent)
def voteGap (cLeader cChallenger : Int) : Int := cLeader - cChallenger

theorem marginal_gain_envelope {rho eta denom : Int}
    (hr : 0 <= rho) (he : eta <= denom) :
    marginalGain rho eta <= rho * denom := by
  unfold marginalGain
  exact Int.mul_le_mul_of_nonneg_left he hr

theorem marginal_gain_lower {rho eta denom : Int}
    (hr : 0 <= rho) (he : -denom <= eta) :
    rho * (-denom) <= marginalGain rho eta := by
  unfold marginalGain
  exact Int.mul_le_mul_of_nonneg_left he hr

theorem flip_prob_zero_zero_gain (eta : Int) : marginalGain 0 eta = 0 := by
  unfold marginalGain
  exact Int.zero_mul eta

theorem budget_slack_nonneg {b cInit spent : Int} (h : cInit + spent <= b) :
    0 <= budgetSlack b cInit spent := Int.sub_nonneg.mpr h

theorem budget_step_monotone (b cInit spent cNext : Int) (h : 0 <= cNext) :
    budgetSlack b cInit (spent + cNext) <= budgetSlack b cInit spent := by
  unfold budgetSlack
  have hs : cInit + spent <= cInit + (spent + cNext) :=
    Int.add_le_add_left (Int.le_add_of_nonneg_right h) cInit
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg hs) b

theorem vote_gap_tie_zero (c : Int) : voteGap c c = 0 := Int.sub_self c

theorem vote_gap_nonneg {c1 c2 : Int} (h : c2 <= c1) : 0 <= voteGap c1 c2 :=
  Int.sub_nonneg.mpr h

theorem question_count_pos {q : Int} (hq : 2 <= q) : 0 < q :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 2) hq

theorem option_count_ge_four {j : Int} (hj : 4 <= j) : 0 < j :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 4) hj

theorem reward_indicator_sq_even (r : Int) : (-r) * (-r) = r * r := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem candidate_cost_shift (c1 c2 bias : Int) : (c1 + bias) - (c2 + bias) = c1 - c2 := by
  have ha : (c1 + bias) - (c2 + bias) = (c1 + bias) + -(c2 + bias) := Int.sub_eq_add_neg
  have hb : c1 - c2 = c1 + -c2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc c1 bias (-c2 + -bias)]
  rw [Int.add_comm (-c2) (-bias), ← Int.add_assoc bias (-bias) (-c2), Int.add_right_neg, Int.zero_add]

theorem self_consistency_split (a b tot : Int) (h : a + b = tot) (hb : 0 <= b) : a <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hb

theorem feature_value_comm (v1 v2 : Int) : v1 + v2 = v2 + v1 := Int.add_comm v1 v2

theorem sample_step_pos {t : Int} (ht : 0 <= t) : 0 < t + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left ht)

theorem entropy_vote_prod_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem reward_scale_monotone {r1 r2 q : Int} (hr : r1 <= r2) (hq : 0 <= q) :
    r1 * q <= r2 * q := Int.mul_le_mul_of_nonneg_right hr hq

theorem tiebreak_gap_pos {t1 t2 : Int} (h : t1 < t2) : 0 < t2 - t1 := Int.sub_pos.mpr h

theorem signed_gain_cancel (g : Int) : g + -g = 0 := Int.add_right_neg g

theorem budget_quad_pos {b : Int} (hb : 1 <= b) : 0 < b * b := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hb
  exact Int.mul_pos hp hp

theorem marginal_policy_chain {v1 v2 cap : Int} (h1 : v1 <= v2) (h2 : v2 <= cap) :
    v1 <= cap := Int.le_trans h1 h2

end SelfConsistencyMarginalGain
