namespace MiniFrontierLabBenchmark

theorem mfl_task_partition_29 : (5 : Nat) + 24 = 29 := rfl

theorem mfl_eight_gpus_per_node : (8 : Nat) > 0 := Nat.succ_pos 7

theorem mfl_pass1_17_500_lt_one_29th : (17 : Nat) * 29 < 500 :=
  Nat.le_add_right 494 6

theorem mfl_pass1_18_500_gt_one_29th : (500 : Nat) < 18 * 29 :=
  Nat.le_add_right 501 21

theorem full_loop_chain_five_stages :
    (1 : Nat) < 2 ∧ (2 : Nat) < 3 ∧ (3 : Nat) < 4 ∧ (4 : Nat) < 5 :=
  And.intro (Nat.le_refl 2) (And.intro (Nat.le_refl 3) (And.intro (Nat.le_refl 4) (Nat.le_refl 5)))

theorem full_loop_half_per_stage_decay : (2 : Nat) * 2 * 2 * 2 * 2 = 32 := rfl

theorem chain_product_le_first (a b c : Int) (ha : 0 <= a) (hb : b <= c) :
    a * b <= a * c :=
  Int.mul_le_mul_of_nonneg_left hb ha

theorem chain_bottleneck_two_stages (p1 p2 den : Int)
    (hp1 : 0 <= p1) (hp2 : 0 <= p2) (hpd : p2 <= den) :
    0 <= p1 * p2 ∧ p1 * p2 <= p1 * den :=
  And.intro (Int.mul_nonneg hp1 hp2) (Int.mul_le_mul_of_nonneg_left hpd hp1)

theorem frontier_bar_pass_margin (score bar : Int) (h : bar <= score) :
    0 <= score - bar :=
  Int.sub_nonneg.mpr h

theorem frontier_bar_fail_gap (score bar : Int) (h : score < bar) :
    0 < bar - score :=
  Int.sub_pos.mpr h

theorem rsi_gap_complement (p : Int) : p + (1 - p) = 1 := by
  rw [Int.sub_eq_add_neg]
  have z : p + -p = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : p + (1 + -p) = 1 + (p + -p) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem eight_models_best_beats_floor (s_best s_floor : Int) (h : s_floor <= s_best) :
    s_floor <= s_best := h

theorem checkpoint_handoff_identity (ckpt_out ckpt_in : Int) (h : ckpt_out = ckpt_in) :
    ckpt_in - ckpt_out = 0 := by
  rw [h, Int.sub_self]

theorem midtraining_follows_pretraining (t_pre t_mid : Nat) (h : 0 < t_mid) :
    t_pre < t_pre + t_mid :=
  Nat.lt_add_of_pos_right h

theorem gpu_hours_scale_linearly (n g : Nat) : n * g = g * n := Nat.mul_comm n g

theorem benchmark_diff_bounded_by_max (solved total : Nat) (h : solved <= total) :
    solved <= total := h

theorem pass_rate_monotone_in_solved (s1 s2 d : Nat) (h : s1 <= s2) :
    s1 * d <= s2 * d :=
  Nat.mul_le_mul_right d h

theorem chain_error_accumulates (e1 e2 : Int) (h1 : 0 <= e1) (h2 : 0 <= e2) :
    0 <= e1 + e2 :=
  Int.add_nonneg h1 h2

theorem stage_pass_threshold_transitive (s b1 b2 : Int) (h1 : b2 <= b1) (h2 : b1 <= s) :
    b2 <= s :=
  Int.le_trans h1 h2

theorem rlhf_final_stage_index_five : (1 : Nat) + 4 = 5 := rfl

end MiniFrontierLabBenchmark
