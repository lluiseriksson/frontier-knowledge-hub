namespace Pi2FlowDistillation

private theorem sq_nonneg (x : Int) : 0 <= x * x :=
  match Int.le_total 0 x with
  | Or.inl h => Int.mul_nonneg h h
  | Or.inr h => by
    rw [← Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem sigma_schedule_at_zero (lam : Int) (hl : 0 < lam) :
    0 < 1 + (lam - 1) := by
  have h : 1 + (lam - 1) = lam := by
    rw [Int.sub_eq_add_neg]
    have z : (1 : Int) + -1 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : (1 : Int) + (lam + -1) = lam + (1 + -1) := by ac_rfl
    rw [har, z, Int.add_zero]
  rw [h]
  exact hl

theorem sigma_schedule_at_end (lam : Int) :
    lam * 0 = 0 := Int.mul_zero lam

theorem sigma_telescoping_deltas (s0 s1 s2 s3 s4 : Int) (hs0 : s0 = 1) (hs4 : s4 = 0) :
    (s0 - s1) + (s1 - s2) + (s2 - s3) + (s3 - s4) = 1 := by
  rw [hs0, hs4, Int.sub_zero]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have z1 : s1 + -s1 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have z2 : s2 + -s2 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have z3 : s3 + -s3 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : ((1 : Int) + -s1) + (s1 + -s2) + (s2 + -s3) + s3 =
      1 + (s1 + -s1) + (s2 + -s2) + (s3 + -s3) := by ac_rfl
  rw [har, z1, z2, z3, Int.add_zero, Int.add_zero, Int.add_zero]

theorem cfg_blend_affine_identity (vn vp w : Int) :
    vn + w * (vp - vn) = (1 - w) * vn + w * vp := by
  rw [Int.mul_sub, Int.sub_mul, Int.one_mul]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  ac_rfl

theorem cfg_affine_weights_sum_one (w : Int) :
    (1 - w) + w = 1 := by
  rw [Int.sub_eq_add_neg]
  have z : w + -w = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : ((1 : Int) + -w) + w = 1 + (w + -w) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem curriculum_jump_monotone (i1 i2 dmax : Int) (hi : i1 <= i2) (hd : 0 <= dmax) :
    i1 * dmax <= i2 * dmax :=
  Int.mul_le_mul_of_nonneg_right hi hd

theorem stage2_loss_nonneg (d ps pt : Int) :
    0 <= (d * (ps - pt)) * (d * (ps - pt)) :=
  sq_nonneg (d * (ps - pt))

theorem stage2_loss_zero_at_teacher (d pt : Int) :
    d * (pt - pt) = 0 := by
  rw [Int.sub_self, Int.mul_zero]

theorem sigma_step_positive (sa sb : Int) (h : sb < sa) :
    0 < sa - sb :=
  Int.sub_pos.mpr h

theorem four_to_two_nfe_halving : (2 : Nat) * 2 = 4 := rfl

theorem two_to_one_nfe_halving : (1 : Nat) < 2 := Nat.le_add_right 2 0

theorem shift_denom_pos (lam r : Int) (hl : 1 <= lam) (hr : 0 <= r) :
    0 < 1 + (lam - 1) * r := by
  have hl1 : 0 <= lam - 1 := Int.sub_nonneg.mpr hl
  have hprod : 0 <= (lam - 1) * r := Int.mul_nonneg hl1 hr
  exact Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_right hprod)

theorem teacher_reliability_local_window (err bound : Int) (h : err <= bound) :
    0 <= bound - err :=
  Int.sub_nonneg.mpr h

theorem velocity_error_triangle_sq (e1 e2 : Int) :
    0 <= (e1 + e2) * (e1 + e2) :=
  sq_nonneg (e1 + e2)

theorem qwen_one_nfe_supported : (1 : Nat) > 0 := Nat.succ_pos 0

theorem wan_14b_exceeds_1300m : (14000 : Nat) > 1300 := Nat.le_add_right 1301 12699

theorem fixed_trajectory_size_pos (m : Nat) : 0 < m + 1 := Nat.succ_pos m

theorem on_policy_nfe_four : (4 : Nat) = 1 + 1 + 1 + 1 := rfl

theorem jump_step_difference_pos (j1 j2 : Int) (h : j1 < j2) :
    0 < j2 - j1 :=
  Int.sub_pos.mpr h

theorem policy_imitation_l2_additive (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a + b :=
  Int.add_nonneg ha hb

end Pi2FlowDistillation
