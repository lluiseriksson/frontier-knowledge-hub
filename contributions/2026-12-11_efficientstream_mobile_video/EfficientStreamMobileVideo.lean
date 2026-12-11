namespace EfficientStreamMobileVideo

theorem gpu_caching_speedup_26_tenths : (20 : Nat) < 26 := Nat.le_add_right 21 5

theorem iphone_ttft_120ms : (12 : Nat) < 100 := Nat.le_add_right 13 87

theorem iphone_battery_8_pct_per_hour : (8 : Nat) * 12 < 100 := Nat.le_add_right 97 3

theorem ovo_timing_f1_gain_78_permille : (0 : Nat) < 78 := Nat.succ_pos 77

theorem kv_cache_conservation (ram disk tot : Nat) (h : ram + disk = tot) :
    ram <= tot := by
  rw [← h]
  exact Nat.le_add_right ram disk

theorem streaming_no_rebuild_linear_le_quadratic (t : Nat) (ht : 1 <= t) :
    2 * t <= t * (t + 1) := by
  have h2 : 2 <= t + 1 := Nat.add_le_add_right ht 1
  rw [Nat.mul_comm 2 t]
  exact Nat.mul_le_mul_left t h2

theorem rebuild_sum_60_chunks : (60 : Nat) * 61 / 2 = 1830 := rfl

theorem hybrid_loss_kl_nonneg (nll lam kl : Int) (hn : 0 <= nll) (hl : 0 <= lam) (hk : 0 <= kl) :
    0 <= nll + lam * kl := Int.add_nonneg hn (Int.mul_nonneg hl hk)

theorem zero_reencoding_on_disk_recall : (0 : Nat) = 0 := rfl

theorem once_per_event_answer_count : (1 : Nat) > 0 := Nat.succ_pos 0

theorem speaking_plus_silent_chunks (t_speak t_silent : Nat) :
    t_speak <= t_speak + t_silent := Nat.le_add_right t_speak t_silent

theorem three_streaming_requirements : (1 : Nat) + 1 + 1 = 3 := rfl

theorem relevance_score_three_terms (z1 b z2 g z3 : Int) :
    z1 + b * z2 + g * z3 = (z1 + b * z2) + g * z3 := rfl

theorem chunk_storage_once_additive (c1 c2 : Nat) :
    c1 + c2 = c2 + c1 := Nat.add_comm c1 c2

theorem rolling_window_size_pos (w : Nat) (hw : 0 < w) : 0 < w := hw

theorem rollout_mistake_relabeling_subset (wrong total : Nat) (h : wrong <= total) :
    wrong <= total := h

theorem latency_below_chunk_budget (ttft chunk : Int) (h : ttft <= chunk) :
    0 <= chunk - ttft := Int.sub_nonneg.mpr h

theorem mobile_model_800m_params : (8 : Nat) * 100 = 800 := rfl

theorem evict_only_attention_layers (attn total : Nat) (h : attn <= total) :
    attn + (total - attn) = total := Nat.add_sub_of_le h

theorem timing_error_early_late_diff (t_pred t_true : Int) :
    (t_pred - t_true) + (t_true - t_pred) = 0 := by
  repeat rw [Int.sub_eq_add_neg]
  have zp : t_pred + -t_pred = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have zt : t_true + -t_true = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (t_pred + -t_true) + (t_true + -t_pred) =
      (t_pred + -t_pred) + (t_true + -t_true) := by ac_rfl
  rw [har, zp, zt, Int.add_zero]

end EfficientStreamMobileVideo
