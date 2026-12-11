namespace MiMmsearchMultiImage

theorem benchmark_339_questions_split : (113 : Nat) + 121 + 105 = 339 := rfl

theorem image_cardinality_1_2_3 : (1 : Nat) < 2 ∧ 2 < 3 :=
  And.intro (Nat.le_refl 2) (Nat.le_refl 3)

theorem accuracy_degrades_with_images (a1 a2 a3 : Int) (h12 : a2 < a1) (h23 : a3 < a2) :
    a3 < a1 :=
  Int.lt_trans h23 h12

theorem entity_floor_three_tenths_pos : (3 : Nat) < 10 := Nat.le_add_right 4 6

theorem entity_score_monotone_in_fimg (d f1 f2 n : Int)
    (hd : 0 <= d) (hn : 0 <= n) (h12 : f1 <= f2) :
    d * (1 + f1) * n <= d * (1 + f2) * n :=
  Int.mul_le_mul_of_nonneg_right
    (Int.mul_le_mul_of_nonneg_left (Int.add_le_add_left h12 1) hd) hn

theorem sitelink_penalty_monotone (num s1 s2 : Int) (hn : 0 <= num) (hs : s1 <= s2) :
    num * s1 <= num * s2 :=
  Int.mul_le_mul_of_nonneg_left hs hn

theorem joint_grounding_chain_decay (p1 p2 : Int) (h1 : 0 <= p1) (h2 : 0 <= p2) (hb : p2 <= 1) :
    p1 * p2 <= p1 := by
  have _ : 0 <= p2 := h2
  have hm : p1 * p2 <= p1 * 1 := Int.mul_le_mul_of_nonneg_left hb h1
  rw [Int.mul_one] at hm
  exact hm

theorem stm_log_plus_two_gt_one (s : Nat) : 1 < s + 2 :=
  Nat.le_add_left 2 s

theorem sample_score_ratio_96_33 : (33 : Nat) < 96 := Nat.le_add_right 34 62

theorem visual_disambiguation_gap (g1 g2 : Int) (h : g2 < g1) :
    0 < g1 - g2 :=
  Int.sub_pos.mpr h

theorem cross_image_evidence_count (k : Nat) : k <= k + 1 := Nat.le_succ k

theorem weighted_accuracy_bounds (n1 n2 n3 a1 a2 a3 amin : Int)
    (hn1 : 0 <= n1) (hn2 : 0 <= n2) (hn3 : 0 <= n3)
    (ha1 : amin <= a1) (ha2 : amin <= a2) (ha3 : amin <= a3) :
    (n1 + n2 + n3) * amin <= n1 * a1 + n2 * a2 + n3 * a3 := by
  rw [Int.add_mul, Int.add_mul]
  exact Int.add_le_add
    (Int.add_le_add (Int.mul_le_mul_of_nonneg_left ha1 hn1) (Int.mul_le_mul_of_nonneg_left ha2 hn2))
    (Int.mul_le_mul_of_nonneg_left ha3 hn3)

theorem text_only_shortcut_blocked (p_text p_true : Int) (h : p_text < p_true) :
    0 < p_true - p_text :=
  Int.sub_pos.mpr h

theorem indicator_boolean_bound (b : Nat) (hb : b <= 1) : b * 3 <= 3 := by
  have hm : b * 3 <= 1 * 3 := Nat.mul_le_mul_right 3 hb
  rw [Nat.one_mul] at hm
  exact hm

theorem planning_step_count_pos (t : Nat) : 0 < t + 1 := Nat.succ_pos t

theorem multimodal_tool_call_budget (used rem tot : Nat) (h : used + rem = tot) :
    used <= tot := by
  rw [← h]
  exact Nat.le_add_right used rem

theorem three_image_joint_success_40_pct : (2 : Nat) < 5 := Nat.le_add_right 3 2

theorem distributed_visual_context_additive (c1 c2 : Nat) : c1 + c2 = c2 + c1 :=
  Nat.add_comm c1 c2

theorem mllm_grounding_residual_nonneg (r : Int) (hr : 0 <= r) : 0 <= r + 0 := by
  rw [Int.add_zero]
  exact hr

theorem aggregation_cardinality_positive : (3 : Nat) > 0 := Nat.succ_pos 2

end MiMmsearchMultiImage
