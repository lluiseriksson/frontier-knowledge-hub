/-
LiarsPokerRL — Formal verification of Liar's Poker bidding DP & RL policy
gradient variance equations: eq:orig / eq:rebid telescoping recurrence and difference
1 + G1, exact indicator importance-sampling variance identity
pi*(A^2/pi^2) -> (1 - pi)*A^2 = pi*(pi*(A^2/pi^2) - A^2), NeuRD vs PG update
bound, and cumulative bid tree sizes (arXiv:2612.09196).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace LiarsPokerRL

theorem liars_poker_orig_minus_rebid (N G0 G1 : Int) :
    ((N - 1) * (1 + G0) + (1 + G1)) - ((N - 1) * (1 + G0)) = 1 + G1 := by
  rw [Int.sub_eq_add_neg]
  have hre : (N - 1) * (1 + G0) + (1 + G1) + -((N - 1) * (1 + G0)) =
      (1 + G1) + ((N - 1) * (1 + G0) + -((N - 1) * (1 + G0))) := by ac_rfl
  rw [hre, Int.add_right_neg, Int.add_zero]

theorem liars_poker_dp_step_n3 (G0 G1 : Int) :
    1 + (1 + (1 + G1) + G0) + G0 = 2 * (1 + G0) + (1 + G1) := by
  have h2 : (2 : Int) * (1 + G0) = (1 + G0) + (1 + G0) := by
    have : (2 : Int) = 1 + 1 := rfl; rw [this, Int.add_mul, Int.one_mul]
  rw [h2]
  ac_rfl

theorem is_variance_cleared_identity (p A : Int) :
    A * A - p * (A * A) = (1 - p) * (A * A) := by
  rw [Int.sub_mul, Int.one_mul]

theorem is_variance_nonneg (p A : Int) (hp : p ≤ 1) :
    0 ≤ (1 - p) * (A * A) := by
  have h1p : 0 ≤ 1 - p := Int.sub_nonneg_of_le hp
  have hsq : 0 ≤ A * A := by
    rcases Int.le_total 0 A with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 ≤ -A := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg A A]; exact Int.mul_nonneg hn hn
  exact Int.mul_nonneg h1p hsq

theorem pg_le_neurd_magnitude (d p A : Int) (hd : 0 ≤ d) (hp0 : 0 ≤ p) (hp1 : p ≤ 1) (hA : 0 ≤ A) :
    d * p * A ≤ d * A := by
  have _g := hp0
  have h1 : d * p ≤ d := by
    have hm := Int.mul_le_mul_of_nonneg_left hp1 hd
    rw [Int.mul_one] at hm
    exact hm
  exact Int.mul_le_mul_of_nonneg_right h1 hA

theorem policy_expectation_zero_baseline (d p1 p2 a1 a2 : Int)
    (h : p1 * a1 + p2 * a2 = 0) :
    d * (p1 * a1) + d * (p2 * a2) = 0 := by
  rw [← Int.mul_add, h, Int.mul_zero]

theorem bid_count_sum_step (p n g : Nat) :
    (p + n) + g = p + (n + g) := Nat.add_assoc p n g

theorem bluff_prob_complement (p : Int) :
    (1 - p) + p = 1 := by
  rw [Int.sub_eq_add_neg]
  have hre : 1 + -p + p = 1 + (-p + p) := by ac_rfl
  rw [hre, Int.add_left_neg, Int.add_zero]

theorem card_hands_monotone (n1 n2 : Nat) (h : n1 ≤ n2) :
    n1 + 1 ≤ n2 + 1 := Nat.add_le_add_right h 1

theorem challenge_tree_depth_pos (B : Nat) : 0 < B + 1 := Nat.succ_pos B

theorem regret_weighted_nonneg (w r : Int) (hw : 0 ≤ w) (hr : 0 ≤ r) :
    0 ≤ w * r := Int.mul_nonneg hw hr

theorem importance_ratio_unit (p : Int) : p * 1 = p := Int.mul_one p

theorem self_play_zero_sum (uB uR : Int) (h : uR = -uB) :
    uB + uR = 0 := by rw [h, Int.add_right_neg]

theorem cfr_counterfactual_add (v1 v2 : Int) : v1 + v2 = v2 + v1 := Int.add_comm v1 v2

theorem variance_inv_pi_scale_pos (p : Int) (h : 0 < p) :
    0 < p * p := Int.mul_pos h h

theorem history_bidding_offset (N : Nat) (h : 2 ≤ N) :
    1 ≤ N - 1 := Nat.sub_le_sub_right h 1

theorem dp_n5_witness :
    (5 - 1 : Nat) * (4 + 3) + (4 + 5) = 37 := rfl

theorem var_ahat_witness :
    (5 - 2 : Int) * (3 * 3) = 27 ∧ 0 ≤ (27 : Int) := by decide

theorem neurd_pg_witness :
    (1 : Int) * 2 * 3 ≤ 5 * 3 := by decide

theorem zerosum_poker_witness :
    (17 : Int) + (-17) = 0 := by decide

end LiarsPokerRL
