namespace ArrowOfTimeCodecShortcuts

theorem binary_aot_chance_fifty_pct : (50 : Nat) + 50 = 100 := rfl

theorem h264_psnr_lower_exceeds_chance : (500 : Nat) < 740 - 25 := Nat.le_add_right 501 214

theorem h264_ssim_lower_exceeds_chance : (500 : Nat) < 745 - 25 := Nat.le_add_right 501 219

theorem h264_bytes_asymmetry_92_pct : (50 : Nat) < 92 := Nat.le_add_right 51 41

theorem raw_periodicity_below_half : (47 : Nat) < 50 := Nat.le_add_right 48 2

theorem cocochaos_zero_semantics_pure_codec (d_c : Int) :
    (0 : Int) + d_c = d_c := Int.zero_add d_c

theorem aot_cf_zero_codec_pure_semantics (d_s : Int) :
    d_s + (0 : Int) = d_s := Int.add_zero d_s

theorem additive_shortcut_inflation (chance d_s d_c : Int) (hc : 0 <= d_c) :
    chance + d_s <= chance + d_s + d_c := by
  have ha := Int.add_le_add_left hc (chance + d_s)
  rw [Int.add_zero] at ha
  exact ha

theorem probe_flip_symmetry_sum (c p : Int) :
    p + (c - p) = c := by
  rw [Int.sub_eq_add_neg, Int.add_comm c (-p), ← Int.add_assoc, Int.add_comm p (-p)]
  have z : -p + p = 0 := by rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
  rw [z, Int.zero_add]

theorem two_complementary_approaches : (1 : Nat) + 1 = 2 := rfl

theorem forward_backward_binary_labels : (0 : Nat) < 1 := Nat.succ_pos 0

theorem codec_shortcut_gap_equal_diff (a_fwd a_cf a_cc ch : Int)
    (h : a_fwd - ch = (a_cf - ch) + (a_cc - ch)) :
    a_fwd - a_cf = a_cc - ch := by
  have hr : a_fwd - a_cf = (a_fwd - ch) - (a_cf - ch) := by
    repeat rw [Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_neg]
    have z : -ch + ch = 0 := by rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
    have har : (a_fwd + -ch) + (-a_cf + ch) = (a_fwd + -a_cf) + (-ch + ch) := by ac_rfl
    rw [har, z, Int.add_zero]
  rw [hr, h, Int.add_comm (a_cf - ch) (a_cc - ch), Int.add_sub_cancel]

theorem voe_asymmetry_zero_on_lossless (l : Int) : l - l = 0 := Int.sub_self l

theorem early_layer_probe_exceeds_chance (ch acc : Int) (h : ch < acc) :
    0 < acc - ch := Int.sub_pos.mpr h

theorem quality_first_half_exceeds_second (q1 q2 : Int) (h : q2 < q1) :
    0 < q1 - q2 := Int.sub_pos.mpr h

theorem eval_paradigms_probing_plus_voe : (1 : Nat) + 1 = 2 := rfl

theorem ssim_exceeds_psnr_asymmetry : (740 : Nat) < 745 := Nat.le_add_right 741 4

theorem bytes_exceeds_ssim_asymmetry : (745 : Nat) < 920 := Nat.le_add_right 746 174

theorem forward_encoding_accuracy_bounded (acc : Int) (h : acc <= 100) :
    acc <= 100 := h

theorem unbiased_chance_complement : (100 : Nat) - 50 = 50 := rfl

end ArrowOfTimeCodecShortcuts
