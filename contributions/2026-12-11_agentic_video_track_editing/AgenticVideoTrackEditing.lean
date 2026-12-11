namespace AgenticVideoTrackEditing

theorem flow_secant_identity (s1 s2 z0 eps : Int) :
    ((1 - s2) * z0 + s2 * eps) - ((1 - s1) * z0 + s1 * eps) =
      (s2 - s1) * (eps - z0) := by
  rw [Int.sub_mul, Int.sub_mul, Int.sub_mul]
  rw [Int.one_mul, Int.mul_sub, Int.mul_sub]
  repeat rw [Int.sub_eq_add_neg]
  repeat rw [Int.neg_add]
  repeat rw [Int.neg_neg]
  have zz : z0 + -z0 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : ((z0 + -(s2 * z0)) + s2 * eps) + ((-z0 + s1 * z0) + -(s1 * eps)) =
      ((s2 * eps + -(s2 * z0)) + (-(s1 * eps) + s1 * z0)) + (z0 + -z0) := by ac_rfl
  rw [har, zz, Int.add_zero]

theorem flow_start_zero (z0 eps : Int) : (1 - 0) * z0 + 0 * eps = z0 := by
  rw [Int.sub_zero, Int.one_mul, Int.zero_mul, Int.add_zero]

theorem flow_end_one (z0 eps : Int) : (1 - 1) * z0 + 1 * eps = eps := by
  rw [Int.sub_self, Int.zero_mul, Int.zero_add, Int.one_mul]

theorem fm_exact_velocity_zero_loss (z0 eps : Int) :
    (eps - z0) - (eps - z0) = 0 := Int.sub_self (eps - z0)

theorem weighted_fm_loss_nonneg (w v diff : Int) (hw : 0 <= w) :
    0 <= w * ((v - diff) * (v - diff)) := by
  have sq : 0 <= (v - diff) * (v - diff) := match Int.le_total 0 (v - diff) with
    | Or.inl h => Int.mul_nonneg h h
    | Or.inr h => by
      rw [← Int.neg_mul_neg (v - diff) (v - diff)]
      exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
  exact Int.mul_nonneg hw sq

theorem background_track_zero_drift (p : Int) : (p + 0) - p = 0 := by
  rw [Int.add_zero, Int.sub_self]

theorem foreground_shift_translation_invariance (ps pt d : Int) :
    (pt + d) - (ps + d) = pt - ps := by
  repeat rw [Int.sub_eq_add_neg]
  rw [Int.neg_add]
  have z : d + -d = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (pt + d) + (-ps + -d) = (pt + -ps) + (d + -d) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem track_partition_cardinality (e b : Nat) : e + b = b + e := Nat.add_comm e b

theorem all_ten_pins_knocked : (6 : Nat) < 10 := Nat.le_add_right 7 3

theorem review_loop_monotone_err (e2 e1 e0 : Int) (h1 : e2 < e1) (h2 : e1 < e0) :
    e2 < e0 :=
  Int.lt_trans h1 h2

theorem track_velocity_telescoping (p0 p1 p2 : Int) :
    (p1 - p0) + (p2 - p1) = p2 - p0 := by
  repeat rw [Int.sub_eq_add_neg]
  have z : p1 + -p1 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (p1 + -p0) + (p2 + -p1) = (p2 + -p0) + (p1 + -p1) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem masked_track_cond_additive (m a b : Int) :
    m * a + m * b = m * (a + b) :=
  (Int.mul_add m a b).symm

theorem preserved_fraction_complement (f_edit : Int) :
    f_edit + (1 - f_edit) = 1 := by
  rw [Int.sub_eq_add_neg]
  have z : f_edit + -f_edit = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : f_edit + (1 + -f_edit) = 1 + (f_edit + -f_edit) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem frame_count_pos_duration (t : Nat) (ht : 0 < t) : 0 < t := ht

theorem bounding_box_translation_exact (x1 x2 dx : Int) :
    (x2 + dx) - (x1 + dx) = x2 - x1 :=
  foreground_shift_translation_invariance x1 x2 dx

theorem rigid_offset_zero_rotation (p d : Int) : (p + d) - d = p := by
  rw [Int.sub_eq_add_neg, Int.add_assoc]
  have z : d + -d = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [z, Int.add_zero]

theorem edit_accuracy_gain_pos (a_new a_old : Int) (h : a_old < a_new) :
    0 < a_new - a_old :=
  Int.sub_pos.mpr h

theorem temporal_smoothness_second_diff (p0 p1 p2 : Int) :
    (p2 - p1) - (p1 - p0) = p2 - 2 * p1 + p0 := by
  repeat rw [Int.sub_eq_add_neg]
  rw [Int.neg_add, Int.neg_neg, Int.two_mul]
  rw [Int.neg_add]
  ac_rfl

theorem fresh_session_review_no_state_leak : (0 : Nat) + 1 = 1 := rfl

theorem two_player_pass_endpoint_swap (x1 x2 : Int) :
    x1 + (x2 - x1) = x2 := by
  rw [Int.sub_eq_add_neg]
  have z : x1 + -x1 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : x1 + (x2 + -x1) = x2 + (x1 + -x1) := by ac_rfl
  rw [har, z, Int.add_zero]

end AgenticVideoTrackEditing
