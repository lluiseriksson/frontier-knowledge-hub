namespace OpenWorldPfke

theorem balanced_accuracy_sum_bounded (tp_num tp_den tn_num tn_den : Int)
    (h1 : tp_num <= tp_den) (h2 : tn_num <= tn_den)
    (hd1 : 0 <= tp_den) (hd2 : 0 <= tn_den) :
    tp_num * tn_den + tn_num * tp_den <= 2 * (tp_den * tn_den) := by
  have hm1 : tp_num * tn_den <= tp_den * tn_den := Int.mul_le_mul_of_nonneg_right h1 hd2
  have hm2 : tn_num * tp_den <= tn_den * tp_den := Int.mul_le_mul_of_nonneg_right h2 hd1
  rw [Int.mul_comm tn_den tp_den] at hm2
  rw [Int.two_mul]
  exact Int.add_le_add hm1 hm2

theorem observation_budget_slack (spent bt : Int) (h : spent <= bt) :
    0 <= bt - spent :=
  Int.sub_nonneg_of_le h

theorem ternary_grounding_partition (k b tot : Nat) (h : k + b = tot) :
    tot - k = b := by
  rw [<- h, Nat.add_sub_cancel_left]

theorem evolution_library_monotone (f1 f2 : Nat) :
    f1 <= f1 + f2 :=
  Nat.le_add_right f1 f2

theorem binary_label_classes : (1 : Nat) + 1 = 2 := rfl

theorem positive_query_cost (c : Int) (hc : 0 < c) :
    0 <= c :=
  Int.le_of_lt hc

theorem pfke_state_tuple_size : (1 : Nat) + 4 = 5 := rfl

theorem robot_action_count_pos (a : Nat) : 0 < a + 1 := Nat.zero_lt_succ a

theorem knowledge_tuple_fields : (4 : Nat) + 4 = 8 := rfl

theorem balanced_acc_tiebreak_half : (1 : Int) + 1 = 2 := rfl

theorem true_positive_le_positives (tp p : Nat) (h : tp <= p) :
    0 <= p - tp := by
  have _h := h
  exact Nat.zero_le (p - tp)

theorem unknown_grounding_monotone (u n : Nat) (h : u <= n) :
    u <= n + 1 :=
  Nat.le_trans h (Nat.le_succ n)

theorem llm_candidate_union_comm (a b : Nat) :
    a + b = b + a :=
  Nat.add_comm a b

theorem hypothesis_revision_step (t : Nat) : t < t + 1 := Nat.lt_succ_self t

theorem zero_budget_zero_queries (q : Int) (h : q = 0) :
    q * 1 = 0 := by
  rw [h, Int.zero_mul]

theorem concept_evidence_assoc (e1 e2 e3 : Nat) :
    (e1 + e2) + e3 = e1 + (e2 + e3) :=
  Nat.add_assoc e1 e2 e3

theorem feature_weight_nonneg (w d : Int) (hw : 0 <= w) (hd : 0 <= d) :
    0 <= w * d :=
  Int.mul_nonneg hw hd

theorem open_world_residual_zero (x : Int) : x - x = 0 := Int.sub_self x

theorem recall_precision_sum_nonneg (r p : Int) (hr : 0 <= r) (hp : 0 <= p) :
    0 <= r + p :=
  Int.add_nonneg hr hp

theorem class_balance_equal_counts : (90 : Int) * 10 = 10 * 90 := rfl

end OpenWorldPfke
