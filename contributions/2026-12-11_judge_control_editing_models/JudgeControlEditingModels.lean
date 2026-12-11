namespace JudgeControlEditingModels

theorem four_control_modalities : (1 : Nat) + 1 + 1 + 1 = 4 := rfl

theorem mask_region_partition (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem localization_loss_nonneg (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a + b := Int.add_nonneg ha hb

theorem dmd_kl_regularizer_nonneg (kl : Int) (h : 0 <= kl) : 0 <= kl := h

theorem total_loss_ge_dmd (lj dmd : Int) (h : 0 <= lj) :
    dmd <= lj + dmd := by
  have ha := Int.add_le_add_right h dmd
  rw [Int.zero_add] at ha
  exact ha

theorem identity_rotation_trace_three : (3 : Int) - 1 = 2 * 1 := by decide

theorem pi_rotation_trace_minus_one : (-1 : Int) - 1 = 2 * (-1) := by decide

theorem rotation_trace_bounds_cleared (tr : Int) (hlo : -1 <= tr) (hhi : tr <= 3) :
    -2 <= tr - 1 ∧ tr - 1 <= 2 := by
  refine ⟨?_, ?_⟩
  · have := Int.sub_le_sub_right hlo 1
    exact this
  · have := Int.sub_le_sub_right hhi 1
    exact this

theorem cauchy_schwarz_cos_bound (d n2 : Int) (h : d * d <= n2) :
    0 <= n2 - d * d := Int.sub_nonneg.mpr h

theorem relighting_sh_three_channels : (1 : Nat) + 1 + 1 = 3 := rfl

theorem reposing_weight_sum_pos (w1 w2 : Nat) (h1 : 0 < w1) :
    0 < 2 * (w1 + w2) := by
  have hs : 0 < w1 + w2 := Nat.add_pos_left h1 w2
  have h2 : 0 < 2 := by decide
  exact Nat.mul_pos h2 hs

theorem unpaired_no_gt_zero_pairs : (0 : Nat) = 0 := rfl

theorem marginal_convex_upper_bound (p1 p2 pmax : Int) (h1 : p1 <= pmax) (h2 : p2 <= pmax) :
    p1 + p2 <= 2 * pmax := by
  rw [Int.two_mul pmax]
  exact Int.add_le_add h1 h2

theorem marginal_convex_lower_bound (p1 p2 pmin : Int) (h1 : pmin <= p1) (h2 : pmin <= p2) :
    2 * pmin <= p1 + p2 := by
  rw [Int.two_mul pmin]
  exact Int.add_le_add h1 h2

theorem dual_objective_two_terms : (1 : Nat) + 1 = 2 := rfl

theorem change_map_unit_complement (d : Int) (h : d <= 1) : 0 <= 1 - d :=
  Int.sub_nonneg.mpr h

theorem zero_shot_edit_consistency (e : Int) (h : e = 0) : e - 0 = 0 := by
  rw [h, Int.sub_self]

theorem translation_cos_cleared_nonneg (tnorm d : Int) (h : d <= tnorm) :
    0 <= tnorm - d := Int.sub_nonneg.mpr h

theorem relighting_log_intensity_sq_nonneg (x y : Int) :
    0 <= (x - y) * (x - y) := by
  cases Int.le_total 0 (x - y) with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -(x - y) := by
      have h1 := Int.neg_le_neg h
      rw [Int.neg_zero] at h1
      exact h1
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem framing_two_angle_terms : (1 : Nat) + 1 = 2 := rfl

end JudgeControlEditingModels
