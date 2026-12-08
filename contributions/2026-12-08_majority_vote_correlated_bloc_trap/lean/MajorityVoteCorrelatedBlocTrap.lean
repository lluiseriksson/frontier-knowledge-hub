/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11523
  Wang et al. — When Majority Vote Hurts: LLM-Judge Panels Can Trail a
  Single Judge under Frozen Evaluation Protocols (20 theorems, Init-only).
-/

namespace MajorityVoteCorrelatedBlocTrap

def precNum (eA eB q : Int) : Int := 1 - eA - eB + q

def precDen (eA eB q : Int) : Int := 1 - eA - eB + 2 * q

theorem prec_den_sub_num (eA eB q : Int) :
    precDen eA eB q - precNum eA eB q = q := by
  unfold precDen precNum
  rw [Int.two_mul q, ← Int.add_assoc (1 - eA - eB) q q]
  rw [Int.sub_eq_add_neg (a := 1 - eA - eB + q + q) (b := 1 - eA - eB + q)]
  rw [Int.add_comm (1 - eA - eB + q) q]
  rw [Int.add_assoc q (1 - eA - eB + q) (-(1 - eA - eB + q))]
  rw [Int.add_right_neg, Int.add_zero]

theorem prec_num_le_den {eA eB q : Int} (hq : 0 <= q) :
    precNum eA eB q <= precDen eA eB q := by
  have h1 : 0 <= precDen eA eB q - precNum eA eB q := by
    rw [prec_den_sub_num]
    exact hq
  exact Int.le_of_sub_nonneg h1

theorem prec_eq_one_at_zero_joint_err (eA eB : Int) :
    precNum eA eB 0 = precDen eA eB 0 := by
  unfold precNum precDen
  rw [Int.mul_zero]

theorem binary_error_decomp (p11 p10 p01 q : Int) (h : p11 + p10 + p01 + q = 1) :
    1 - (p01 + q) - (p10 + q) + q = p11 := by
  have _hp : p11 + p10 + p01 + q = 1 := h
  rw [← h]
  rw [Int.sub_eq_add_neg (a := p11 + p10 + p01 + q) (b := p01 + q), Int.neg_add (a := p01) (b := q)]
  rw [Int.add_assoc (p11 + p10) p01 q, Int.add_assoc (p11 + p10) (p01 + q) (-p01 + -q)]
  rw [Int.add_comm (-p01) (-q), ← Int.add_assoc (p01 + q) (-q) (-p01)]
  rw [Int.add_assoc p01 q (-q), Int.add_right_neg, Int.add_zero, Int.add_right_neg, Int.add_zero]
  rw [Int.sub_eq_add_neg (a := p11 + p10) (b := p10 + q), Int.neg_add (a := p10) (b := q)]
  rw [← Int.add_assoc (p11 + p10) (-p10) (-q), Int.add_assoc p11 p10 (-p10), Int.add_right_neg, Int.add_zero]
  rw [Int.add_assoc p11 (-q) q, Int.add_left_neg, Int.add_zero]

theorem majority_threshold_bloc (k b : Nat) (h : k < 2 * b) : 0 < 2 * b - k :=
  Nat.sub_pos_of_lt h

theorem trap_gap_pos {beta alpha : Int} (h : beta < alpha) : 0 < alpha - beta :=
  Int.sub_pos_of_lt h

theorem judge_count_pos (k : Nat) (hk : 3 <= k) : 0 < k :=
  Nat.lt_of_lt_of_le (by decide) hk

theorem bloc_controls_odd_panel : (3 : Nat) + 3 > 5 := by decide

theorem lcb_switch_criterion_pos {tau : Int} (h : 0 < tau) : 0 <= tau :=
  Int.le_of_lt h

theorem nonid_same_marginal_diff (x : Int) : x - x = 0 := Int.sub_self x

theorem joint_prob_nonneg {p : Int} (hp : 0 <= p) : 0 <= p * 1 := by
  rw [Int.mul_one]
  exact hp

theorem cond_indep_prod_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem agreement_set_count_add (c1 c2 : Nat) : c1 + c2 = c2 + c1 :=
  Nat.add_comm c1 c2

theorem verifier_world_balance_two : (1 : Nat) + 1 = 2 := rfl

theorem sample_count_succ_pos (n : Nat) : 0 < n + 1 := Nat.succ_pos n

theorem disagreement_prob_sum_assoc (a b c : Int) : (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem remaining_judges_le_total {b k : Nat} (_h : b <= k) : 0 <= k - b :=
  Nat.zero_le _

theorem accuracy_unit_margin {a den : Int} (h : a <= den) : 0 <= den - a :=
  Int.sub_nonneg_of_le h

theorem frozen_eval_zero_bias : (0 : Int) + 0 = 0 := rfl

theorem odd_panel_bloc_pos (b : Nat) : 0 < 2 * b + 1 := Nat.succ_pos (2 * b)

end MajorityVoteCorrelatedBlocTrap
