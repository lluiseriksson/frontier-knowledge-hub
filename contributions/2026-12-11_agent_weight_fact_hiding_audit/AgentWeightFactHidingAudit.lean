namespace AgentWeightFactHidingAudit

theorem hidden_facts_ten_of_hundred : (100 : Nat) - 10 = 90 := rfl

theorem restored_checkpoints_miss_three_emb : (13 : Nat) - 10 = 3 := rfl

theorem non_hiding_remaining_five : (18 : Nat) - 13 = 5 := rfl

theorem collateral_forgetting_four_of_five : (4 : Nat) < 5 := Nat.le_refl 5

theorem zero_restored_in_18_unlearned : (0 : Nat) < 18 := Nat.succ_pos 17

theorem weight_cipher_exact_restore (w d : Int) : (w + d) - d = w :=
  Int.add_sub_cancel w d

theorem nat_excess_3_to_8_positive : (3 : Nat) <= 8 := Nat.le_add_right 3 5

theorem exp_lower_bound_cube_above_19 : (27 : Nat) ^ 3 > 19 * 1000 :=
  Nat.le_add_right 19001 682

theorem forward_pass_budget_conservation (used rem tot : Nat) (h : used + rem = tot) :
    used <= tot := by
  rw [← h]
  exact Nat.le_add_right used rem

theorem audit_failure_not_removal (p_rem p_untrained gap : Int)
    (hg : p_rem - p_untrained = gap) (hpos : 0 < gap) :
    p_untrained < p_rem := by
  have hsub : 0 < p_rem - p_untrained := by
    rw [hg]
    exact hpos
  exact Int.sub_pos.mp hsub

theorem recovery_ratio_10_13_above_75_pct : (10 : Nat) * 100 > 75 * 13 :=
  Nat.le_add_right 976 24

theorem one_b_param_scale_pos (p : Nat) : 0 < p + 1 := Nat.succ_pos p

theorem three_model_families_pos : (1 : Nat) + 1 + 1 = 3 := rfl

theorem zero_gradient_steps_exact : (0 : Nat) * 100 = 0 := rfl

theorem embedding_row_norm_change_nonzero (w1 w2 : Int) (h : w1 < w2) :
    0 < w2 - w1 :=
  Int.sub_pos.mpr h

theorem weight_perturbation_triangle (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a + b :=
  Int.add_nonneg ha hb

theorem retained_fact_drop_gap (r_before r_after : Int) (h : r_after < r_before) :
    0 < r_before - r_after :=
  Int.sub_pos.mpr h

theorem log_prob_nats_nonneg_gap (l1 l2 : Int) (h : l2 <= l1) :
    0 <= l1 - l2 :=
  Int.sub_nonneg.mpr h

theorem mask_involution_zero_sum (d : Int) : d + -d = 0 := by
  rw [← Int.sub_eq_add_neg, Int.sub_self]

theorem audit_completeness_strict : (10 : Nat) < 13 := Nat.le_add_right 11 2

end AgentWeightFactHidingAudit
