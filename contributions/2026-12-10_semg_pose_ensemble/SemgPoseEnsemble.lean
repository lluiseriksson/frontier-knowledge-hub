namespace SemgPoseEnsemble

theorem ensemble_simplex_sum_128 :
    (45 : Nat) * 2 + 15 + 15 + 8 = 128 := rfl

theorem two_step_mse_offset_dyn_decomp (e1 e2 : Int) :
    2 * (e1 * e1 + e2 * e2) =
      (e1 + e2) * (e1 + e2) + (e1 - e2) * (e1 - e2) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  have e21 : e2 * e1 = e1 * e2 := Int.mul_comm e2 e1
  rw [e21]
  have cl : 2 * (e1 * e1) + 2 * (e2 * e2) = e1 * e1 + e1 * e1 + (e2 * e2 + e2 * e2) := by
    rw [Int.two_mul (e1 * e1), Int.two_mul (e2 * e2)]
  have cr : e1 * e1 + e1 * e2 + (e1 * e2 + e2 * e2) +
      (e1 * e1 + -(e1 * e2) + (-(e1 * e2) + e2 * e2)) =
      e1 * e1 + e1 * e1 + (e2 * e2 + e2 * e2) +
        ((e1 * e2 + -(e1 * e2)) + (e1 * e2 + -(e1 * e2))) := by ac_rfl
  rw [cl, cr, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem l1_cancellation_gap_nonneg (wa sb : Int) (h : sb <= wa) :
    0 <= wa - sb :=
  Int.sub_nonneg_of_le h

theorem kd_loss_convex_upper (w lp lt : Int)
    (hw0 : 0 <= w) (hw1 : w <= 1) (hle : lt <= lp) :
    (1 - w) * lp + w * lt <= lp := by
  have hd : 0 <= lp - lt := Int.sub_nonneg_of_le hle
  have hm := Int.mul_nonneg hw0 hd
  have _gw := hw1
  rw [Int.mul_sub] at hm
  rw [Int.sub_mul, Int.one_mul, Int.sub_eq_add_neg]
  have e : lp + -(w * lp) + w * lt = lp + -(w * lp - w * lt) := by
    rw [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_assoc]
  rw [e]
  have hn : -(w * lp - w * lt) <= 0 := by
    have ht := Int.add_le_add_right hm (-(w * lp - w * lt))
    rw [Int.zero_add, Int.add_right_neg] at ht
    exact ht
  have ht2 := Int.add_le_add_left hn lp
  rw [Int.add_zero] at ht2
  exact ht2

theorem joint_count_twenty_pos : (0 : Nat) < 20 := Nat.zero_lt_succ 19

theorem offset_mse_nonneg (b : Int) :
    0 <= b * b := by
  match Int.le_total 0 b with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -b := by
      have ht := Int.add_le_add_right h (-b)
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-b) * (-b) = b * b := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem pooled_mae_nonneg (s : Int) (hs : 0 <= s) :
    0 <= 180 * s :=
  Int.mul_nonneg (Int.le.intro 180 rfl) hs

theorem blend_error_reduction (lSum c : Int) (hc : 0 <= c) :
    lSum - c <= lSum := by
  rw [Int.sub_eq_add_neg]
  have ht := Int.add_le_add_right hc (-c)
  rw [Int.zero_add, Int.add_right_neg] at ht
  have ht2 := Int.add_le_add_left ht lSum
  rw [Int.add_zero] at ht2
  exact ht2

theorem window_frame_count_prod (w t : Nat) (hw : 1 <= w) (ht : 1 <= t) :
    1 <= w * t :=
  Nat.mul_pos hw ht

theorem signed_error_shift_cancel (y hat : Int) :
    (hat - y) + (y - hat) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have e : hat + -y + (y + -hat) = (hat + -hat) + (y + -y) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_right_neg, Int.add_zero]

theorem dynamic_residual_zero_mean (e1 e2 : Int) (h : e1 + e2 = 0) :
    e2 + e1 = 0 := by
  rw [Int.add_comm, h]

theorem pose_angle_prediction_monotone (p1 p2 : Int) (h : p1 <= p2) :
    p1 + 1 <= p2 + 1 :=
  Int.add_le_add_right h 1

theorem trim_ensemble_size_ge_two : (2 : Nat) <= 12 := by decide

theorem ensemble_weights_scaled_pos : (0 : Nat) < 45 := Nat.zero_lt_succ 44

theorem kd_teacher_student_gap (ls lt : Int) (h : lt <= ls) :
    0 <= ls - lt :=
  Int.sub_nonneg_of_le h

theorem sample_total_dim (n t : Nat) :
    20 * (n * t) = (20 * n) * t :=
  (Nat.mul_assoc 20 n t).symm

theorem mse_decomp_sum_comm (mOff mDyn : Int) :
    mOff + mDyn = mDyn + mOff :=
  Int.add_comm mOff mDyn

theorem zero_dynamic_variance_const (b : Int) :
    b - b = 0 :=
  Int.sub_self b

theorem zero_offset_error : (0 : Int) * 0 = 0 := rfl

theorem identity_kd_weight_one : (1 : Int) - 1 = 0 := rfl

end SemgPoseEnsemble
