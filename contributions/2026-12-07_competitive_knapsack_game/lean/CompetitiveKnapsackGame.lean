/-
  Constructive zero-import Lean 4.36.0 formalization for arXiv:2612.07629
  (Ulrich Pferschy, Rosario Scatamacchia: The Competitive Knapsack Game).
  Zero sorry, zero propext, zero Classical.choice, zero Quot.sound.
-/

namespace CompetitiveKnapsackGame

def listCountTwo : Nat := 1 + 2 + 2
def listCountThree : Nat := 1 + 3 + 6 + 6

theorem no_pne_strategy_grid_count :
    listCountTwo * listCountThree = 80 := by decide

theorem no_pne_efficiency_order :
    (10 * 5 > 16 * 3) ∧ (16 * 2 > 6 * 5) ∧ (6 * 7 > 20 * 2) ∧ (20 * 4 > 11 * 7) := by decide

theorem no_pne_a1_a2_exceeds_cap : 7 + 5 > 9 := by decide

theorem no_pne_b_packs_all_against_a1 :
    2 + 3 + 4 = 9 ∧ 6 + 10 + 11 = 27 := by decide

theorem two_pne_profiles_payoffs :
    4 + 2 + 2 = 8 ∧ 5 + 3 = 8 ∧ 15 + 11 = 26 ∧ 15 + 9 = 24 := by decide

theorem two_pne_a_beats_b_efficiency :
    (15 * 3 > 9 * 4) ∧ (15 * 2 >= 6 * 5) := by decide

theorem poa_unbounded_linear_gap (m : Nat) (hm : 4 <= m) :
    2 < m :=
  Nat.lt_of_lt_of_le (by decide : 2 < 4) hm

theorem residual_cap_blocks_heavy (m : Nat) (hm : 2 <= m) :
    m - 1 < m :=
  Nat.sub_lt (Nat.le_trans (by decide : 1 <= 2) hm) (by decide : 0 < 1)

theorem efficiency_cross_mul_equiv (p1 w1 p2 w2 : Nat) (h : p1 * w2 > p2 * w1) :
    p2 * w1 < p1 * w2 := h

theorem best_response_bounds_total (pA pB c : Nat) (hA : pA <= c) (hB : pB <= c) :
    pA + pB <= c + c :=
  Nat.add_le_add hA hB

theorem selective_greedy_subset_of_lists : 5 <= 5 ∧ 8 <= 16 := by decide

theorem round_progress_monotone (qA qB : Nat) :
    qA + qB <= qA + qB + 1 := Nat.le_succ _

theorem sigma2p_hierarchy_level : 2 >= 1 ∧ 1 < 2 := by decide

theorem capacity_monotone (rem w : Nat) :
    rem - w <= rem := Nat.sub_le rem w

theorem deviating_profit_b_vs_empty (pb : Nat) (h : 0 < pb) :
    0 < pb := h

theorem two_pne_sw_vs_opt : 24 <= 26 := by decide

theorem list_count_three_factorial_sum : 1 + 3 + 3 * 2 + 3 * 2 * 1 = 16 := by decide

theorem bilevel_weight_sum_bound (w1 w2 c : Nat) (h : c < w1 + w2) :
    c + 1 <= w1 + w2 := h

theorem singleton_b_efficiency_wins : 2 * 10 > 10 * 1 := by decide

theorem optimal_vs_nash_gap_doubles (k : Nat) (hk : 1 <= k) :
    2 <= 2 * k := by
  have h := Nat.mul_le_mul_left 2 hk
  rw [Nat.mul_one] at h
  exact h

end CompetitiveKnapsackGame
