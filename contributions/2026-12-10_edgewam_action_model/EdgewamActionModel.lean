namespace EdgewamActionModel

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem action_affine_left_endpoint (qmin qmax : Int) :
    2 * qmin + (-1 + 1) * (qmax - qmin) = 2 * qmin := by
  have hz : (-1 : Int) + 1 = 0 := rfl
  rw [hz, Int.zero_mul, Int.add_zero]

theorem action_affine_right_endpoint (qmin qmax : Int) :
    2 * qmin + (1 + 1) * (qmax - qmin) = 2 * qmax := by
  have ht : (1 : Int) + 1 = 2 := rfl
  rw [ht, Int.mul_sub]
  simp only [Int.sub_eq_add_neg]
  have g : 2 * qmin + (2 * qmax + -(2 * qmin)) = 2 * qmax + (2 * qmin + -(2 * qmin)) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_zero]

theorem joint_range_nonneg (qmin qmax : Int) (h : qmin <= qmax) :
    0 <= qmax - qmin :=
  Int.sub_nonneg_of_le h

theorem spatial_mask_error_nonneg (m y1 y2 : Int) (hm : 0 <= m) :
    0 <= m * ((y1 - y2) * (y1 - y2)) :=
  Int.mul_nonneg hm (sq_nonneg (y1 - y2))

theorem dual_arm_joint_count : (6 : Nat) + 6 = 12 := rfl

theorem frobenius_rot_diff_nonneg (r1 r2 : Int) :
    0 <= (r1 - r2) * (r1 - r2) :=
  sq_nonneg (r1 - r2)

theorem masked_out_error_zero (e : Int) : 0 * e = 0 := Int.zero_mul e

theorem multi_loss_sum_nonneg (lv la lp ls : Int)
    (h1 : 0 <= lv) (h2 : 0 <= la) (h3 : 0 <= lp) (h4 : 0 <= ls) :
    0 <= lv + la + lp + ls :=
  Int.add_nonneg (Int.add_nonneg (Int.add_nonneg h1 h2) h3) h4

theorem position_error_zero_exact (p : Int) : p - p = 0 := Int.sub_self p

theorem gating_scale_positive (l : Nat) : 0 < l + 1 := Nat.zero_lt_succ l

theorem residual_gate_zero_id (q : Int) : q + 0 = q := Int.add_zero q

theorem arm_symmetry_sum (a1 a2 : Int) :
    a1 + a2 = a2 + a1 :=
  Int.add_comm a1 a2

theorem trajectory_horizon_pos (t : Nat) : 0 < t + 1 := Nat.zero_lt_succ t

theorem feature_channel_count_pos (c : Nat) (hc : 1 <= c) :
    0 < c :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hc

theorem chordal_sin_bound_gap (f : Int) (h : f <= 8) :
    0 <= 8 - f :=
  Int.sub_nonneg_of_le h

theorem sample_count_partition (k n : Nat) (h : k <= n) :
    (n - k) + k = n :=
  Nat.sub_add_cancel h

theorem pose_weight_nonneg (lam lp : Int) (hl : 0 <= lam) (hp : 0 <= lp) :
    0 <= lam * lp :=
  Int.mul_nonneg hl hp

theorem encoder_step_monotone (k : Nat) : k < k + 1 := Nat.lt_succ_self k

theorem loss_sum_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem zero_ori_error_identity : (2 : Int) * 0 = 0 := rfl

end EdgewamActionModel
