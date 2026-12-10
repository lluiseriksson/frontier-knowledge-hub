namespace MultimodalInfoDensity

theorem kappa_bounds_nonneg (a k : Int) (h : 1 <= a * k) (_hk : 1 < k) :
    0 <= a * k - 1 :=
  Int.sub_nonneg_of_le h

theorem kappa_unit_at_perfect (k : Int) (hk : 1 < k) :
    0 < k - 1 :=
  Int.sub_pos_of_lt hk

theorem gain_telescoping_three (l0 l1 l2 l3 : Int) :
    (l1 - l0) + (l2 - l1) + (l3 - l2) = l3 - l0 := by
  simp only [Int.sub_eq_add_neg]
  have g : l1 + -l0 + (l2 + -l1) + (l3 + -l2) = l3 + -l0 + (l1 + -l1) + (l2 + -l2) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem kl_divergence_exact_dyadic : (2 : Int) * 1 - 1 = 1 := rfl

theorem token_cost_positive (c : Int) (hc : 0 < c) :
    0 <= c :=
  Int.le_of_lt hc

theorem density_ratio_pos (g l : Int) (hg : 0 < g) (hl : 0 < l) :
    0 < g * l :=
  Int.mul_pos hg hl

theorem modality_count_pos (m : Nat) : 0 < m + 1 := Nat.zero_lt_succ m

theorem token_sequence_len (t : Nat) : t < t + 1 := Nat.lt_succ_self t

theorem evidence_gain_monotone (g1 g2 : Int) (h : g1 <= g2) :
    0 <= g2 - g1 :=
  Int.sub_nonneg_of_le h

theorem posterior_entropy_drop (h1 h2 : Int) (h : h2 <= h1) :
    0 <= h1 - h2 :=
  Int.sub_nonneg_of_le h

theorem class_count_k_two (k : Nat) (hk : 2 <= k) :
    0 < k - 1 :=
  Nat.sub_pos_of_lt hk

theorem eps_smoothing_pos (r eps : Int) (hr : 0 <= r) (he : 0 < eps) :
    0 < r + eps :=
  Int.lt_of_lt_of_le he (Int.le_add_of_nonneg_left hr)

theorem attention_logits_shift_comm (a b : Int) :
    a + b = b + a :=
  Int.add_comm a b

theorem zero_gain_at_chance : (1 : Int) - 1 = 0 := rfl

theorem bit_cost_partition (c1 c2 tot : Nat) (h : c1 + c2 = tot) :
    tot - c1 = c2 := by
  rw [<- h, Nat.add_sub_cancel_left]

theorem cross_task_average_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem kl_symmetry_zero_at_base (p : Int) :
    p - p = 0 :=
  Int.sub_self p

theorem scale_gamma_nonneg (g : Int) (hg : 0 <= g) :
    0 <= 2 * g :=
  Int.mul_nonneg (Int.le.intro 2 rfl) hg

theorem transport_region_count_pos (r : Nat) (hr : 1 <= r) :
    0 < r :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hr

theorem zero_cost_penalty : (0 : Int) * 1 = 0 := rfl

end MultimodalInfoDensity
