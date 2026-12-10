namespace EditAnimateInstructionContrast

theorem parallelogram_flow_contrast_identity (x y : Int) :
    2 * (x * x + y * y) = (x + y) * (x + y) + (x - y) * (x - y) := by
  have h1 : (x + y) * (x + y) = x * x + 2 * (x * y) + y * y := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have hc : y * x = x * y := Int.mul_comm y x
    have h2 : x * y + x * y = 2 * (x * y) := (Int.two_mul (x * y)).symm
    have ha : (x * x + x * y) + (y * x + y * y) = x * x + (x * y + x * y) + y * y := by
      rw [hc]
      ac_rfl
    rw [ha, h2]
  have h2 : (x - y) * (x - y) = x * x - 2 * (x * y) + y * y := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_neg]
    have hc : y * x = x * y := Int.mul_comm y x
    have hs : -(x * y) + -(y * x) = -(2 * (x * y)) := by
      rw [hc, ← Int.neg_add, ← Int.two_mul]
    have ha : (x * x + -(x * y)) + (-(y * x) + y * y) =
        x * x + (-(x * y) + -(y * x)) + y * y := by ac_rfl
    rw [ha, hs]
  rw [h1, h2, Int.sub_eq_add_neg]
  have z : 2 * (x * y) + -(2 * (x * y)) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har :
      (x * x + 2 * (x * y) + y * y) + (x * x + -(2 * (x * y)) + y * y) =
      (x * x + x * x) + (y * y + y * y) + (2 * (x * y) + -(2 * (x * y))) := by ac_rfl
  rw [har, z, Int.add_zero, ← Int.two_mul (x * x), ← Int.two_mul (y * y), ← Int.mul_add]

theorem instruction_contrast_weight_boost (lam wd : Int) (hl : 0 <= lam) (hw : 0 < wd) :
    lam < lam + 4 * wd := by
  have _hl := hl
  have hw4 : 0 < 4 * wd := Int.mul_pos (Int.le.intro 3 rfl : (0 : Int) < 4) hw
  exact Int.lt_add_of_pos_right lam hw4

theorem guidance_recovery_unit (v0 vr vrt : Int) :
    v0 + 1 * (vr - v0) + 1 * (vrt - vr) = vrt := by
  rw [Int.one_mul, Int.one_mul]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have z1 : v0 + -v0 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have z2 : vr + -vr = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : v0 + (vr + -v0) + (vrt + -vr) = (v0 + -v0) + (vr + -vr) + vrt := by ac_rfl
  rw [har, z1, z2, Int.zero_add, Int.zero_add]

theorem guidance_zero_null_cond (v0 drv : Int) :
    v0 + 0 * drv = v0 := by
  rw [Int.zero_mul, Int.add_zero]

theorem motion_difference_antisym (fa fb : Int) :
    (fa - fb) + (fb - fa) = 0 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have za : fa + -fa = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have zb : -fb + fb = 0 := by rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
  have har : (fa + -fb) + (fb + -fa) = (fa + -fa) + (-fb + fb) := by ac_rfl
  rw [har, za, zb, Int.add_zero]

theorem shared_velocity_sum_comm (a b : Int) :
    a + b = b + a :=
  Int.add_comm a b

theorem contrast_loss_nonneg (df dv : Int) :
    0 <= (df - dv) * (df - dv) := by
  match Int.le_total 0 (df - dv) with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn := Int.neg_nonneg_of_nonpos h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem flow_step_horizon_pos (t : Nat) :
    0 < t + 1 :=
  Nat.succ_pos t

theorem reference_shortcut_penalty_pos (w l : Int) (hw : 0 < w) (hl : 0 < l) :
    0 < w * l :=
  Int.mul_pos hw hl

theorem paired_video_count_two : (1 : Nat) + 1 = 2 := rfl

theorem velocity_offset_cancel (v d : Int) :
    (v + d) - d = v :=
  Int.add_sub_cancel v d

theorem limb_pose_preservation (p1 p2 : Int) (h : p1 = p2) :
    p1 - p2 = 0 := by
  rw [h, Int.sub_self]

theorem motion_attribute_inc (a : Nat) :
    a < a + 1 :=
  Nat.lt_succ_self a

theorem frame_embedding_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem noise_level_scale_one (s : Int) :
    s * 1 = s :=
  Int.mul_one s

theorem edit_direction_monotone (d1 d2 : Nat) (h : d1 <= d2) :
    d1 <= d2 + 1 :=
  Nat.le_trans h (Nat.le_succ d2)

theorem zero_instruction_shortcut (d : Int) :
    d - d = 0 :=
  Int.sub_self d

theorem text_prompt_token_cap (t tmax : Nat) (h : t <= tmax) :
    0 <= tmax - t := by
  have _h := h
  exact Nat.zero_le (tmax - t)

theorem background_motion_stay (b1 b2 : Int) (h : b1 <= b2) :
    0 <= b2 - b1 :=
  Int.sub_nonneg_of_le h

theorem diffusion_timestep_ratio : (2 : Int) * 2 = 4 := rfl

end EditAnimateInstructionContrast
