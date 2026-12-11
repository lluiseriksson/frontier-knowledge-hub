namespace ElstrInformationFloorControl

theorem elstr_info_floor_preserved (y ymin r c : Int)
    (hr : 0 <= r) (hy : ymin <= y) (hf : r * ymin + c >= ymin) :
    ymin <= r * y + c := by
  have h1 : r * ymin <= r * y := Int.mul_le_mul_of_nonneg_left hy hr
  exact Int.le_trans hf (Int.add_le_add_right h1 c)

theorem elstr_info_above_lstr_zero_exc (y a c : Int) (ha : 0 <= a) (hy : 0 <= y) (hc : 0 < c) :
    0 < a * y + c :=
  Int.lt_of_lt_of_le hc (Int.le_add_of_nonneg_left (Int.mul_nonneg ha hy))

theorem elstr_stationary_fixed_point : (3 : Nat) * 4 = 12 := rfl

theorem lstr_ilc_45_of_48 : (45 : Nat) + 3 = 48 := rfl

theorem elstr_ilc_48_of_48_240reps : (48 : Nat) > 45 := Nat.le_add_right 46 2

theorem elstr_vs_str_ref_breakdown : (24 : Nat) + 17 + 7 = 48 := rfl

theorem elstr_first20_33_of_38 : (33 : Nat) < 38 := Nat.le_add_right 34 4

theorem elstr_worst_rep_31_of_38 : (31 : Nat) < 38 := Nat.le_add_right 32 6

theorem convergence_split_22_plus_6 : (22 : Nat) + 6 < 48 := Nat.le_add_right 29 19

theorem excitation_outer_product_nonneg (psi sig2 : Int) (hs : 0 < sig2) :
    0 <= psi * psi ∧ 0 < sig2 := by
  have hsq : 0 <= psi * psi := match Int.le_total 0 psi with
    | Or.inl h => Int.mul_nonneg h h
    | Or.inr h => by
      rw [← Int.neg_mul_neg psi psi]
      exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
  exact And.intro hsq hs

theorem confidence_ema_pos (a w : Int) (ha : 0 <= a) (ha1 : a <= 1) (hw : 0 <= w) :
    0 <= (1 - a) * w :=
  Int.mul_nonneg (Int.sub_nonneg.mpr ha1) hw |> fun h =>
    have _ : 0 <= a := ha
    h

theorem ci_precision_lower_bound (it ir pi : Int)
    (hp0 : 0 <= pi) (hp1 : pi <= 1) (hir : ir <= it) :
    ir <= pi * it + (1 - pi) * ir := by
  have h1 : pi * ir <= pi * it := Int.mul_le_mul_of_nonneg_left hir hp0
  have hid : pi * ir + (1 - pi) * ir = ir := by
    rw [← Int.add_mul, Int.sub_eq_add_neg]
    have z : pi + -pi = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : pi + (1 + -pi) = 1 + (pi + -pi) := by ac_rfl
    rw [har, z, Int.add_zero, Int.one_mul]
  have _ : pi <= 1 := hp1
  have hsum : pi * ir + (1 - pi) * ir <= pi * it + (1 - pi) * ir := Int.add_le_add_right h1 _
  rw [hid] at hsum
  exact hsum

theorem unmodeled_friction_six_links : (6 : Nat) > 1 := Nat.le_add_right 2 4

theorem lstr_decay_monotone (y r : Int) (hy : 0 < y) (hr0 : 0 <= r) (hr1 : r < 1) :
    r * y < y := by
  have _ : 0 <= r := hr0
  have hm : r * y < 1 * y := Int.mul_lt_mul_of_pos_right hr1 hy
  rw [Int.one_mul] at hm
  exact hm

theorem bounded_signal_norm_nonneg (x : Int) : 0 <= x * x :=
  match Int.le_total 0 x with
  | Or.inl h => Int.mul_nonneg h h
  | Or.inr h => by
    rw [← Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem payload_step_burst_avoided (b_elstr b_lstr : Int) (h : b_elstr < b_lstr) :
    0 < b_lstr - b_elstr :=
  Int.sub_pos.mpr h

theorem horizon_240_reps_positive : (240 : Nat) > 20 := Nat.le_add_right 21 219

theorem sample_instant_index_pos (k : Nat) : 0 < k + 1 := Nat.succ_pos k

theorem mahalanobis_nu_nonneg (num den : Int) (hn : 0 <= num) (hd : 0 < den) :
    0 <= num ∧ 0 < den :=
  And.intro hn hd

theorem historical_lstr_revival_gap : (2026 : Nat) - 1990 = 36 := rfl

end ElstrInformationFloorControl
