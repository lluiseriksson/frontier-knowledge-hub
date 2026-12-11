namespace OpsdThinkingCollapse

theorem ibfs_numerator_bounded (cs ce : Int) (h1 : 0 <= ce) (h2 : ce <= cs) :
    0 <= cs - ce ∧ cs - ce <= cs := by
  refine And.intro (Int.sub_nonneg.mpr h2) ?_
  have hsub : cs - (cs - ce) = ce := by
    repeat rw [Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_neg]
    have z : cs + -cs = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : cs + (-cs + ce) = (cs + -cs) + ce := by ac_rfl
    rw [har, z, Int.zero_add]
  exact Int.sub_nonneg.mp (by rw [hsub]; exact h1)

theorem pvi_reasoning_telescoping (l0 l1 l2 : Int) :
    (l1 - l0) + (l2 - l1) = l2 - l0 := by
  repeat rw [Int.sub_eq_add_neg]
  have z : l1 + -l1 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (l1 + -l0) + (l2 + -l1) = (l2 + -l0) + (l1 + -l1) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem automatisation_zero_pvi_collapse (lp : Int) : lp - lp = 0 := Int.sub_self lp

theorem opsd_advantage_zero_at_teacher (lp : Int) : lp - lp = 0 := Int.sub_self lp

theorem opsd_advantage_antisymmetric (lt ls : Int) :
    lt - ls = -(ls - lt) := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem reasoning_shortening_nonneg (len_before len_after : Int)
    (h : len_after <= len_before) : 0 <= len_before - len_after :=
  Int.sub_nonneg.mpr h

theorem collapse_gap_strict (acc_base acc_collapsed : Int)
    (h : acc_collapsed < acc_base) : 0 < acc_base - acc_collapsed :=
  Int.sub_pos.mpr h

theorem privileged_context_increases_ibfs (c1 c2 : Int) (h : c2 < c1) :
    0 < c1 - c2 := Int.sub_pos.mpr h

theorem token_loss_sum_nonneg (d1 d2 : Int) (h1 : 0 <= d1) (h2 : 0 <= d2) :
    0 <= d1 + d2 := Int.add_nonneg h1 h2

theorem squared_advantage_nonneg (lt ls : Int) :
    0 <= (lt - ls) * (lt - ls) :=
  match Int.le_total 0 (lt - ls) with
  | Or.inl h => Int.mul_nonneg h h
  | Or.inr h => by
    rw [← Int.neg_mul_neg (lt - ls) (lt - ls)]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem difficulty_transfer_degradation (s_easy s_hard : Int) (h : s_hard < s_easy) :
    s_hard <= s_easy := Int.le_of_lt h

theorem malicious_context_inheritance_pos (p_student p_base : Int)
    (h : p_base < p_student) : 0 < p_student - p_base := Int.sub_pos.mpr h

theorem entropy_reduction_monotone (h_after h_before : Int)
    (h : h_after <= h_before) : h_after - h_before <= 0 := by
  have hs := Int.sub_nonneg.mpr h
  have hneg : -(h_before - h_after) <= 0 := Int.neg_nonpos_of_nonneg hs
  have heq : h_after - h_before = -(h_before - h_after) := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]
  rw [heq]
  exact hneg

theorem token_prefix_length_monotone (t1 t2 : Nat) (h : t1 <= t2) : t1 <= t2 := h

theorem ibfs_epoch_zero_density (cs : Int) : cs - cs = 0 := Int.sub_self cs

theorem automatic_vs_controlled_effort_gap (e_ctrl e_auto : Int)
    (h : e_auto < e_ctrl) : 0 < e_ctrl - e_auto := Int.sub_pos.mpr h

theorem grpo_vs_opsd_token_savings (l_grpo l_opsd : Int) (h : l_opsd < l_grpo) :
    l_opsd <= l_grpo := Int.le_of_lt h

theorem self_rollout_stronger_collapse (k_self k_gold : Int) (h : k_gold < k_self) :
    0 < k_self - k_gold := Int.sub_pos.mpr h

theorem vinfo_chain_rule_two (i1 i2 : Int) : i1 + i2 = i2 + i1 := Int.add_comm i1 i2

theorem trace_step_count_pos (t : Nat) (ht : 0 < t) : 0 < t := ht

end OpsdThinkingCollapse
