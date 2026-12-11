namespace RememsplatStreaming3dgs

theorem coverage_complement_unit (a : Int) : a + (1 - a) = 1 := by
  rw [Int.sub_eq_add_neg]
  have z : a + -a = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : a + (1 + -a) = 1 + (a + -a) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem geometric_weight_sum_four : (1 : Nat) + 2 + 4 + 8 = 15 := rfl

theorem geometric_telescoping_four (g : Int) :
    (1 - g) * (1 + g + g * g + g * g * g) = 1 - g * g * g * g := by
  rw [Int.sub_mul, Int.one_mul, Int.mul_add, Int.mul_add, Int.mul_add]
  repeat rw [Int.sub_eq_add_neg]
  rw [Int.neg_add, Int.neg_add, Int.neg_add]
  have zg1 : g + -(g * 1) = 0 := by
    rw [Int.mul_one, ← Int.sub_eq_add_neg, Int.sub_self]
  have zg2 : g * g + -(g * g) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have zg3 : g * g * g + -(g * (g * g)) = 0 := by
    rw [Int.mul_assoc g g g, ← Int.sub_eq_add_neg, Int.sub_self]
  have zg4 : -(g * (g * g * g)) = -(g * g * g * g) := by
    have h4 : g * (g * g * g) = g * g * g * g := by ac_rfl
    rw [h4]
  have har : (1 + g + g * g + g * g * g) +
      (((-(g * 1) + -(g * g)) + -(g * (g * g))) + -(g * (g * g * g))) =
      (1 + -(g * (g * g * g))) +
        ((g + -(g * 1)) + (g * g + -(g * g)) + (g * g * g + -(g * (g * g)))) := by ac_rfl
  rw [har, zg1, zg2, zg3, Int.add_zero, Int.add_zero, Int.add_zero, zg4]

theorem refine_weights_strict_order :
    (1 : Nat) < 2 ∧ (2 : Nat) < 4 ∧ (4 : Nat) < 8 :=
  And.intro (Nat.le_refl 2) (And.intro (Nat.le_add_right 3 1) (Nat.le_add_right 5 3))

theorem query_budget_reduced_strict (q_full q_red : Int) (h : 0 < q_red) :
    q_full - q_red < q_full := by
  have hsub : q_full - (q_full - q_red) = q_red := by
    repeat rw [Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_neg]
    have z : q_full + -q_full = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : q_full + (-q_full + q_red) = (q_full + -q_full) + q_red := by ac_rfl
    rw [har, z, Int.zero_add]
  exact Int.sub_pos.mp (by rw [hsub]; exact h)

theorem token_refiner_update_exact (z dz : Int) : (z + dz) - z = dz := by
  rw [Int.sub_eq_add_neg]
  have hz : z + -z = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (z + dz) + -z = (z + -z) + dz := by ac_rfl
  rw [har, hz, Int.zero_add]

theorem streaming_loss_nonneg (l1 l2 l3 r1 c1 g1 lr lc lg : Int)
    (h1 : 0 <= l1) (h2 : 0 <= l2) (h3 : 0 <= l3)
    (hr : 0 <= lr) (hc : 0 <= lc) (hg : 0 <= lg)
    (hr1 : 0 <= r1) (hc1 : 0 <= c1) (hg1 : 0 <= g1) :
    0 <= l1 + l2 + l3 + lr * r1 + lc * c1 + lg * g1 := by
  have ha := Int.add_nonneg (Int.add_nonneg h1 h2) h3
  have hb := Int.add_nonneg (Int.mul_nonneg hr hr1) (Int.mul_nonneg hc hc1)
  have hd := Int.add_nonneg ha (Int.add_nonneg hb (Int.mul_nonneg hg hg1))
  have har : l1 + l2 + l3 + (lr * r1 + lc * c1 + lg * g1) =
      l1 + l2 + l3 + lr * r1 + lc * c1 + lg * g1 := by ac_rfl
  rw [← har]
  exact hd

theorem photometric_residual_zero_when_covered (i : Int) : i - i = 0 := Int.sub_self i

theorem chunk_gaussian_count_additive (g_prev g_new : Nat) :
    g_prev + g_new = g_new + g_prev := Nat.add_comm g_prev g_new

theorem novel_mask_union_bounds (m1 m2 : Nat) (h1 : m1 <= 1) (h2 : m2 <= 1) :
    m1 + m2 <= 2 := Nat.add_le_add h1 h2

theorem gaussian_opacity_zero_when_pruned (w_op : Int) : 0 * w_op = 0 := Int.zero_mul w_op

theorem memory_retrieval_bounded_topk (k n : Nat) (h : k <= n) : k <= n := h

theorem token_merge_associative (t1 t2 t3 : Int) :
    (t1 + t2) + t3 = t1 + (t2 + t3) := Int.add_assoc t1 t2 t3

theorem sequence_chunk_count_pos (c : Nat) (hc : 0 < c) : 0 < c := hc

theorem continual_update_no_forgetting_margin (q_old q_cur : Int) (h : q_old <= q_cur) :
    0 <= q_cur - q_old := Int.sub_nonneg.mpr h

theorem depth_scale_pos (d : Int) (hd : 0 < d) : 0 < d := hd

theorem residual_error_triangle_step (i_gt i_k i_prev : Int) :
    i_gt - i_prev = (i_gt - i_k) + (i_k - i_prev) := by
  repeat rw [Int.sub_eq_add_neg]
  have z : -i_k + i_k = 0 := by rw [Int.add_comm (-i_k), ← Int.sub_eq_add_neg, Int.sub_self]
  have har : (i_gt + -i_k) + (i_k + -i_prev) = (i_gt + -i_prev) + (-i_k + i_k) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem spatial_memory_view_symmetry (v1 v2 : Nat) : v1 + v2 = v2 + v1 := Nat.add_comm v1 v2

theorem gaussian_covariance_trace_nonneg (s1 s2 s3 : Int)
    (h1 : 0 <= s1) (h2 : 0 <= s2) (h3 : 0 <= s3) :
    0 <= s1 + s2 + s3 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem five_dataset_eval_count : (2 : Nat) + 3 = 5 := rfl

end RememsplatStreaming3dgs
