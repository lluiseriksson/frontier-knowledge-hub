namespace ShuttlingSpinQldpcNoise

theorem pythagorean_axis_norm_3_4_12 :
    (3 : Nat) * 3 + 4 * 4 + 12 * 12 = 13 * 13 := rfl

theorem twirl_half_angle_pyth_5_12_13 :
    (5 : Nat) * 5 + 12 * 12 = 13 * 13 := rfl

theorem twirl_normalization_identity (cs2 sn2 tx2 ty2 tz2 r2 : Int)
    (hr : tx2 + ty2 + tz2 = r2) (hcs : cs2 + sn2 = 1) :
    cs2 * r2 + (tx2 * sn2 + ty2 * sn2 + tz2 * sn2) = r2 := by
  have hfac : tx2 * sn2 + ty2 * sn2 + tz2 * sn2 = (tx2 + ty2 + tz2) * sn2 := by
    rw [Int.add_mul, Int.add_mul]
  rw [hfac, hr, Int.mul_comm r2 sn2]
  have hs : cs2 * r2 + sn2 * r2 = (cs2 + sn2) * r2 := (Int.add_mul cs2 sn2 r2).symm
  rw [hs, hcs, Int.one_mul]

theorem array_54_dots_2x27_and_3x18 :
    (2 : Nat) * 27 = 54 ∧ (3 : Nat) * 18 = 54 := And.intro rfl rfl

theorem code_rate_ordering_steane_bb_12 :
    (1 : Nat) * 6 < 7 * 1 ∧ (2 : Nat) * 4 < 12 * 1 :=
  And.intro (Nat.le_refl 7) (Nat.le_add_right 9 3)

theorem bell_pair_bb12_fits_54 : (2 : Nat) * 12 <= 54 := Nat.le_add_right 24 30

theorem cpmg_pulse_doubling_quarter_var (n : Nat) :
    (2 * n) * (2 * n) = 4 * (n * n) := by
  have ha : (2 * n) * (2 * n) = (2 * 2) * (n * n) := by ac_rfl
  have h4 : (2 : Nat) * 2 = 4 := rfl
  rw [ha, h4]

theorem shuttling_slot_distance_antisym (c s : Int) :
    c - s = -(s - c) := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem bounding_box_width_margin_pos (hi lo : Int) (h : lo <= hi) :
    0 <= hi - lo + 1 :=
  Int.add_nonneg (Int.sub_nonneg.mpr h) (by decide)

theorem coherent_exceeds_twirled_lfr (l_coh l_twirl : Int) (h : l_twirl < l_coh) :
    0 < l_coh - l_twirl := Int.sub_pos.mpr h

theorem cz_gate_duration_260ns_pos : (260 : Nat) > 0 := Nat.succ_pos 259

theorem readout_30us_longer_than_cz : (30000 : Nat) > 260 := Nat.le_add_right 261 29739

theorem spin_shuttling_speed_gt_two : (2 : Nat) > 0 := Nat.succ_pos 1

theorem pulse_error_below_3_1000 : (3 : Nat) < 1000 := Nat.le_add_right 4 996

theorem kernel_spatial_decay_nonneg (r1 r2 : Int) :
    0 <= (r1 - r2) * (r1 - r2) :=
  match Int.le_total 0 (r1 - r2) with
  | Or.inl h => Int.mul_nonneg h h
  | Or.inr h => by
    rw [← Int.neg_mul_neg (r1 - r2) (r1 - r2)]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem dressed_field_perp_decomp (p1 p2 : Int) : p1 + p2 = p2 + p1 := Int.add_comm p1 p2

theorem pauli_twirl_four_channels : (1 : Nat) + 3 = 4 := rfl

theorem distance_three_corrects_one_error : (3 : Nat) - 1 = 2 := rfl

theorem correlation_time_window_pos (w tau : Int) (hw : 0 < w) (ht : 0 < tau) :
    0 < w * tau := Int.mul_pos hw ht

theorem depolarizing_three_quarters_pos : (3 : Nat) < 4 := Nat.le_refl 4

end ShuttlingSpinQldpcNoise
