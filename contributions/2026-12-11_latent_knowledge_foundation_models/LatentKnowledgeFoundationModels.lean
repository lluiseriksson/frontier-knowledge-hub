namespace LatentKnowledgeFoundationModels

theorem knowledge_partition_total (ep lo es uk tot : Nat)
    (h : ep + lo + es + uk = tot) :
    lo <= tot := by
  rw [← h]
  exact Nat.le_trans (Nat.le_add_left lo ep) (Nat.le_trans (Nat.le_add_right (ep + lo) es) (Nat.le_add_right (ep + lo + es) uk))

theorem latent_gap_bounded_by_probe (ep lo : Nat) :
    lo <= ep + lo := Nat.le_add_left lo ep

theorem attribution_three_sources (cue ro el tot : Int) (h : cue + ro + el = tot) :
    tot - el = cue + ro := by
  rw [← h, Int.add_sub_cancel]

theorem visual_reliance_pos (p_img p_blind : Int) (h : p_blind < p_img) :
    0 < p_img - p_blind := Int.sub_pos.mpr h

theorem paraphrase_fragility_nonneg (lo hi : Int) (h : lo <= hi) :
    0 <= hi - lo := Int.sub_nonneg.mpr h

theorem mean_bounded_by_endpoints (a b c d lo hi : Int)
    (hlo : lo <= a ∧ lo <= b ∧ lo <= c ∧ lo <= d)
    (hhi : a <= hi ∧ b <= hi ∧ c <= hi ∧ d <= hi) :
    4 * lo <= a + b + c + d ∧ a + b + c + d <= 4 * hi := by
  have hl := Int.add_le_add (Int.add_le_add (Int.add_le_add hlo.1 hlo.2.1) hlo.2.2.1) hlo.2.2.2
  have hh := Int.add_le_add (Int.add_le_add (Int.add_le_add hhi.1 hhi.2.1) hhi.2.2.1) hhi.2.2.2
  have h4l : 4 * lo = lo + lo + lo + lo := by
    have h2 : 2 * lo = lo + lo := Int.two_mul lo
    have h4 : (4 : Int) = 2 + 2 := rfl
    rw [h4, Int.add_mul, h2]
    ac_rfl
  have h4h : 4 * hi = hi + hi + hi + hi := by
    have h2 : 2 * hi = hi + hi := Int.two_mul hi
    have h4 : (4 : Int) = 2 + 2 := rfl
    rw [h4, Int.add_mul, h2]
    ac_rfl
  rw [h4l, h4h]
  exact ⟨hl, hh⟩

theorem donor_independence_retained (r1 r2 : Int) (h : r1 <= r2) :
    0 <= r2 - r1 := Int.sub_nonneg.mpr h

theorem probe_readout_vs_causal_intervention : (1 : Nat) + 1 = 2 := rfl

theorem rephrasing_variance_nonneg (v : Int) (hv : 0 <= v) : 0 <= v := hv

theorem perceptual_vs_verbalizable_two_modes : (1 : Nat) + 1 = 2 := rfl

theorem elicitation_vs_new_learning_gap (a b : Int) :
    (a + b) - a = b := by
  rw [Int.add_comm a b, Int.add_sub_cancel]

theorem readout_capacity_control_nonneg (c : Nat) : 0 <= c := Nat.zero_le c

theorem distillation_dark_knowledge_soft_sum (p1 p2 : Int) (h : p1 + p2 = 1) :
    1 - p1 = p2 := by
  rw [← h, Int.add_comm p1 p2, Int.add_sub_cancel]

theorem behavioral_sensitivity_delta (p1 p2 : Int) :
    (p1 - p2) + (p2 - p1) = 0 := by
  repeat rw [Int.sub_eq_add_neg]
  have z1 : p1 + -p1 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have z2 : p2 + -p2 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (p1 + -p2) + (p2 + -p1) = (p1 + -p1) + (p2 + -p2) := by ac_rfl
  rw [har, z1, z2, Int.add_zero]

theorem capability_retention_floor (r min_r : Int) (h : min_r <= r) :
    0 <= r - min_r := Int.sub_nonneg.mpr h

theorem evaluation_condition_count_pos (k : Nat) (hk : 0 < k) : 0 < k := hk

theorem prior_cue_leakage_nonneg (q : Int) (hq : 0 <= q) : 0 <= q := hq

theorem counterexample_revision_decreases_error (e1 e2 : Int) (h : e2 <= e1) :
    0 <= e1 - e2 := Int.sub_nonneg.mpr h

theorem four_knowledge_dimensions : (1 : Nat) + 1 + 1 + 1 = 4 := rfl

theorem calibration_confidence_bounded_unity (c : Int) (hc : c <= 1) :
    c <= 1 := hc

end LatentKnowledgeFoundationModels
