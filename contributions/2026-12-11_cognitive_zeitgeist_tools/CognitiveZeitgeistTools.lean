namespace CognitiveZeitgeistTools

theorem corpus_exceeds_160_papers : (161 : Nat) > 160 := Nat.le_refl 161

theorem net_augmentation_balance_pos (aug dim : Int) (h : dim < aug) :
    0 < aug - dim := Int.sub_pos.mpr h

theorem net_diminishment_balance_neg (aug dim : Int) (h : aug < dim) :
    aug - dim < 0 := by
  have hp : 0 < dim - aug := Int.sub_pos.mpr h
  have hneg : -(dim - aug) < 0 := Int.neg_neg_of_pos hp
  have heq : aug - dim = -(dim - aug) := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]
  rw [heq]
  exact hneg

theorem kchart_diff_antisymmetric (s1 s2 : Int) :
    s1 - s2 = -(s2 - s1) := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem kchart_self_diff_zero (s : Int) : s - s = 0 := Int.sub_self s

theorem kchart_triangle_step (a b c : Int) :
    a - c = (a - b) + (b - c) := by
  repeat rw [Int.sub_eq_add_neg]
  have z : -b + b = 0 := by rw [Int.add_comm (-b), ← Int.sub_eq_add_neg, Int.sub_self]
  have har : (a + -b) + (b + -c) = (a + -c) + (-b + b) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem weighted_dimension_sum_nonneg (w1 w2 v1 v2 : Int)
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (hv1 : 0 <= v1) (hv2 : 0 <= v2) :
    0 <= w1 * v1 + w2 * v2 :=
  Int.add_nonneg (Int.mul_nonneg hw1 hv1) (Int.mul_nonneg hw2 hv2)

theorem convex_cohort_lower_bound (w1 w2 smin s1 s2 : Int)
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (hsum : w1 + w2 = 1)
    (hs1 : smin <= s1) (hs2 : smin <= s2) :
    smin <= w1 * s1 + w2 * s2 := by
  have hm1 : w1 * smin <= w1 * s1 := Int.mul_le_mul_of_nonneg_left hs1 hw1
  have hm2 : w2 * smin <= w2 * s2 := Int.mul_le_mul_of_nonneg_left hs2 hw2
  have hadd := Int.add_le_add hm1 hm2
  rw [← Int.add_mul, hsum, Int.one_mul] at hadd
  exact hadd

theorem convex_cohort_upper_bound (w1 w2 smax s1 s2 : Int)
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (hsum : w1 + w2 = 1)
    (hs1 : s1 <= smax) (hs2 : s2 <= smax) :
    w1 * s1 + w2 * s2 <= smax := by
  have hm1 : w1 * s1 <= w1 * smax := Int.mul_le_mul_of_nonneg_left hs1 hw1
  have hm2 : w2 * s2 <= w2 * smax := Int.mul_le_mul_of_nonneg_left hs2 hw2
  have hadd := Int.add_le_add hm1 hm2
  rw [← Int.add_mul, hsum, Int.one_mul] at hadd
  exact hadd

theorem five_dimension_weight_sum : (4 : Nat) + 4 + 5 + 5 + 2 = 20 := rfl

theorem cognitive_tax_additive (t_in t_proc t_out : Int) :
    (t_in + t_proc) + t_out = t_in + (t_proc + t_out) :=
  Int.add_assoc t_in t_proc t_out

theorem age_group_count_additive (youth adult senior : Nat) :
    youth + adult + senior = youth + (adult + senior) :=
  Nat.add_assoc youth adult senior

theorem tool_lineage_monotone (t_book t_calc t_llm : Int)
    (h1 : t_book < t_calc) (h2 : t_calc < t_llm) : t_book < t_llm :=
  Int.lt_trans h1 h2

theorem attention_load_bounded (a amax : Int) (h : a <= amax) :
    0 <= amax - a := Int.sub_nonneg.mpr h

theorem memory_offload_zero_drift (m d : Int) (hd : d = 0) :
    m - d = m := by rw [hd, Int.sub_zero]

theorem assistive_margin_doubled (m : Int) : m + m = 2 * m :=
  (Int.two_mul m).symm

theorem squared_kchart_separation_nonneg (s1 s2 : Int) :
    0 <= (s1 - s2) * (s1 - s2) :=
  match Int.le_total 0 (s1 - s2) with
  | Or.inl h => Int.mul_nonneg h h
  | Or.inr h => by
    rw [← Int.neg_mul_neg (s1 - s2) (s1 - s2)]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem bci_future_horizon_pos (h : Nat) (hh : 0 < h) : 0 < h := hh

theorem zero_tax_baseline_identity (c : Int) : c + 0 = c := Int.add_zero c

theorem pairwise_rank_transitivity (a b c : Nat) (h1 : a <= b) (h2 : b <= c) :
    a <= c := Nat.le_trans h1 h2

end CognitiveZeitgeistTools
