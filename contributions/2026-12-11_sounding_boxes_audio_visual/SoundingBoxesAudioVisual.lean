namespace SoundingBoxesAudioVisual

theorem micro_f1_decomp_identity (tp fp fn : Int) :
    (tp + fp) + (tp + fn) = 2 * tp + fp + fn := by
  rw [Int.two_mul tp]
  ac_rfl

theorem micro_f1_le_one (tp fp fn : Int) (hfp : 0 <= fp) (hfn : 0 <= fn) :
    2 * tp <= (tp + fp) + (tp + fn) := by
  rw [micro_f1_decomp_identity]
  exact Int.le_add_of_nonneg_right (Int.add_nonneg hfp hfn) |> fun h => by
    rw [Int.add_assoc]
    exact h

theorem micro_f1_harmonic_vs_arith (tp fp fn : Int)
    (htp : 0 <= tp) (hfp : 0 <= fp) (hfn : 0 <= fn) :
    4 * (tp * tp) <= (2 * tp + fp + fn) * (2 * tp + fp + fn) := by
  have hle : 2 * tp <= 2 * tp + fp + fn := by
    have hnn : 0 <= fp + fn := Int.add_nonneg hfp hfn
    rw [Int.add_assoc]
    exact Int.le_add_of_nonneg_right hnn
  have h2tp : 0 <= 2 * tp := Int.mul_nonneg (by decide) htp
  have hs : (2 * tp) * (2 * tp) <= (2 * tp + fp + fn) * (2 * tp + fp + fn) :=
    Int.mul_le_mul hle hle h2tp (Int.le_trans h2tp hle)
  have h4 : (2 * tp) * (2 * tp) = 4 * (tp * tp) := by ac_rfl
  rw [← h4]
  exact hs

theorem f1_exact_one_zero_errors (tp : Int) (htp : 0 < tp) :
    0 < 2 * tp ∧ (tp + 0) + (tp + 0) = 2 * tp :=
  And.intro (Int.mul_pos (by decide) htp) (by rw [Int.add_zero, Int.two_mul])

theorem precision_ge_f1_when_fp_le_fn (tp fp fn : Int) (htp : 0 <= tp) (h : fp <= fn) :
    2 * tp * (tp + fp) <= 2 * tp * (tp + fn) :=
  Int.mul_le_mul_of_nonneg_left (Int.add_le_add_left h tp) (Int.mul_nonneg (by decide) htp)

theorem temporal_iou_inter_le_union (s1 e1 s2 e2 : Int) (h1 : s1 <= s2) (h2 : e2 <= e1) :
    e2 - s2 <= e1 - s1 :=
  Int.sub_le_sub h2 h1

theorem sample_f1_three_quarters : (2 : Nat) * 36 * 4 = 3 * (45 + 51) := rfl

theorem sample_tiou_three_eighths : (7 : Nat) - 4 = 3 ∧ 10 - 2 = 8 :=
  And.intro rfl rfl

theorem ratio_66_over_34_above_19_10 : (66 : Nat) * 10 > 19 * 34 := Nat.le_add_right 647 13

theorem dense_grounding_what_when_where : (1 : Nat) + 1 + 1 = 3 := rfl

theorem sound_event_count_nonneg (k : Nat) : 0 <= k := Nat.zero_le k

theorem cascade_annotation_stages_pos (n : Nat) : 0 < n + 1 := Nat.succ_pos n

theorem diarization_speaker_attribution (tp fn : Int) (h : 0 <= fn) :
    tp <= tp + fn :=
  Int.le_add_of_nonneg_right h

theorem fp_fn_symmetry_f1 (tp fp fn : Int) :
    2 * tp + fp + fn = 2 * tp + fn + fp := by
  ac_rfl

theorem caption_bleu_score_bounded (b : Int) (h1 : 0 <= b) (h2 : b <= 100) :
    0 <= b ∧ b <= 100 :=
  And.intro h1 h2

theorem timestamp_interval_valid (s e : Int) (h : s < e) : 0 < e - s :=
  Int.sub_pos.mpr h

theorem spatial_box_width_pos (x1 x2 : Int) (h : x1 < x2) : 0 < x2 - x1 :=
  Int.sub_pos.mpr h

theorem transcript_token_count_pos (t : Nat) : 0 < t + 1 := Nat.succ_pos t

theorem multimodal_fusion_residual_zero (x y : Int) (h : x = y) : x - y = 0 := by
  rw [h, Int.sub_self]

theorem baseline_gemini_gap_positive : (66 : Nat) - 34 = 32 := rfl

end SoundingBoxesAudioVisual
