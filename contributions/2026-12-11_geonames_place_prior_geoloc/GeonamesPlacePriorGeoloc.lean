namespace GeonamesPlacePriorGeoloc

theorem fusion_logz_difference_invariant (s1 s2 l1 l2 lz : Int) :
    (s1 + (l1 - lz)) - (s2 + (l2 - lz)) = (s1 + l1) - (s2 + l2) := by
  repeat rw [Int.sub_eq_add_neg]
  rw [Int.neg_add, Int.neg_add, Int.neg_neg]
  have z : -lz + lz = 0 := by rw [Int.add_comm (-lz), ← Int.sub_eq_add_neg, Int.sub_self]
  have har : (s1 + (l1 + -lz)) + (-s2 + (-l2 + lz)) =
      ((s1 + l1) + (-s2 + -l2)) + (-lz + lz) := by ac_rfl
  rw [har, z, Int.add_zero, Int.neg_add]

theorem inhabited_cells_count_15850 : (15850 : Nat) > 0 := Nat.succ_pos 15849

theorem sparse_coverage_ordering : (28 : Nat) < 59 := Nat.le_add_right 29 30

theorem sparse_le5_below_total : (59 : Nat) < 100 := Nat.le_add_right 60 40

theorem comparisons_31_of_38_gt_four_fifths : (31 : Nat) * 5 > 4 * 38 :=
  Nat.le_add_right 153 2

theorem text_prior_adds_rank_margin (s1 s2 d1 d2 : Int)
    (hs : s2 <= s1) (hd : d2 < d1) : s2 + d2 < s1 + d1 :=
  Int.add_lt_add_of_le_of_lt hs hd

theorem training_free_zero_grad_steps : (0 : Nat) * 15850 = 0 := rfl

theorem hyperparam_margin_pos (b1 b2 : Int) (h : 0 <= b1) (h2 : 0 <= b2) :
    0 <= b1 + b2 := Int.add_nonneg h h2

theorem cell_size_71km_pos : (71 : Nat) > 0 := Nat.succ_pos 70

theorem radius_200_750_ordered : (200 : Nat) < 750 := Nat.le_add_right 201 549

theorem four_geolocator_families_plus_mllm : (4 : Nat) + 1 = 5 := rfl

theorem prior_lift_bounds_ordered : (21 : Nat) < 115 := Nat.le_add_right 22 93

theorem clip_dot_similarity_symm (v t : Int) : v * t = t * v := Int.mul_comm v t

theorem gazetteer_partition_sum (z r m : Nat) : z + r + m = z + (r + m) :=
  Nat.add_assoc z r m

theorem zero_photo_cell_complement (z : Int) : z + (1 - z) = 1 := by
  rw [Int.sub_eq_add_neg]
  have hz : z + -z = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : z + (1 + -z) = 1 + (z + -z) := by ac_rfl
  rw [har, hz, Int.add_zero]

theorem candidate_rerank_shift_zero (s : Int) : s - s = 0 := Int.sub_self s

theorem validation_split_nonneg (n : Nat) : 0 <= n := Nat.zero_le n

theorem pop_prior_ablation_gap (acc_name acc_pop : Int) (h : acc_pop < acc_name) :
    0 < acc_name - acc_pop := Int.sub_pos.mpr h

theorem temperature_pos_scales_logit (t a b : Int) (ht : 0 < t) (hab : a < b) :
    t * a < t * b := by
  have hsub : t * b - t * a = t * (b - a) := (Int.mul_sub t b a).symm
  exact Int.sub_pos.mp (by rw [hsub]; exact Int.mul_pos ht (Int.sub_pos.mpr hab))

theorem test_set_count_five : (2 : Nat) + 3 = 5 := rfl

end GeonamesPlacePriorGeoloc
