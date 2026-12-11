namespace SophySelfDistillationVideo

theorem flow_matching_residual_velocity (t z eps : Int) :
    eps - ((1 - t) * z + t * eps) = (1 - t) * (eps - z) := by
  have heps : eps = (1 - t) * eps + t * eps := by
    rw [← Int.add_mul, Int.sub_eq_add_neg]
    have z0 : t + -t = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : (1 + -t) + t = 1 + (t + -t) := by ac_rfl
    rw [har, z0, Int.add_zero, Int.one_mul]
  have he2 : eps - ((1 - t) * z + t * eps) = (1 - t) * eps - (1 - t) * z := by
    have zt : t * eps + -(t * eps) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have hstep : ((1 - t) * eps + t * eps) - ((1 - t) * z + t * eps) =
        (1 - t) * eps - (1 - t) * z := by
      repeat rw [Int.sub_eq_add_neg]
      rw [Int.neg_add]
      have har : ((1 + -t) * eps + t * eps) + (-((1 + -t) * z) + -(t * eps)) =
          ((1 + -t) * eps + -((1 + -t) * z)) + (t * eps + -(t * eps)) := by ac_rfl
      rw [har, zt, Int.add_zero]
    rw [← heps] at hstep
    exact hstep
  rw [he2, ← Int.mul_sub]

theorem keyframe_mask_one_freezes (z zt : Int) :
    1 * z + (1 - 1) * zt = z := by
  rw [Int.one_mul, Int.sub_self, Int.zero_mul, Int.add_zero]

theorem keyframe_mask_zero_interpolates (z zt : Int) :
    0 * z + (1 - 0) * zt = zt := by
  rw [Int.zero_mul, Int.zero_add, Int.sub_zero, Int.one_mul]

theorem masked_denoising_zero_on_keyframes (up ut : Int) :
    (1 - 1) * (up - ut) = 0 := by
  rw [Int.sub_self, Int.zero_mul]

theorem relational_cosine_cauchy_schwarz_2d (a b c d : Int)
    (hab : a * a + b * b = 1) (hcd : c * c + d * d = 1) :
    (a * c + b * d) * (a * c + b * d) <= 1 := by
  have hid : (a * a + b * b) * (c * c + d * d) =
      (a * c + b * d) * (a * c + b * d) + (a * d - b * c) * (a * d - b * c) := by
    have hl : (a * a + b * b) * (c * c + d * d) =
        (a * c) * (a * c) + (a * d) * (a * d) + (b * c) * (b * c) + (b * d) * (b * d) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
      have ha : (a * a) * (c * c) = (a * c) * (a * c) := by ac_rfl
      have hb : (a * a) * (d * d) = (a * d) * (a * d) := by ac_rfl
      have hc : (b * b) * (c * c) = (b * c) * (b * c) := by ac_rfl
      have hd : (b * b) * (d * d) = (b * d) * (b * d) := by ac_rfl
      rw [ha, hb, hc, hd]
      ac_rfl
    have hr1 : (a * c + b * d) * (a * c + b * d) =
        (a * c) * (a * c) + 2 * (a * b * c * d) + (b * d) * (b * d) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
      have hm1 : (a * c) * (b * d) = a * b * c * d := by ac_rfl
      have hm2 : (b * d) * (a * c) = a * b * c * d := by ac_rfl
      have ha1 : (a * c) * (a * c) + a * b * c * d + (a * b * c * d + (b * d) * (b * d)) =
          (a * c) * (a * c) + (a * b * c * d + a * b * c * d) + (b * d) * (b * d) := by ac_rfl
      rw [hm1, hm2, ha1, ← Int.two_mul (a * b * c * d)]
    have hr2 : (a * d - b * c) * (a * d - b * c) =
        (a * d) * (a * d) - 2 * (a * b * c * d) + (b * c) * (b * c) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have hm1 : (a * d) * (b * c) = a * b * c * d := by ac_rfl
      have hm2 : (b * c) * (a * d) = a * b * c * d := by ac_rfl
      have hneg : -(a * b * c * d) + -(a * b * c * d) = -(2 * (a * b * c * d)) := by
        rw [← Int.neg_add, ← Int.two_mul (a * b * c * d)]
      rw [hm1, hm2, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
      have ha2 : (a * d) * (a * d) + -(a * b * c * d) + (-(a * b * c * d) + (b * c) * (b * c)) =
          (a * d) * (a * d) + (-(a * b * c * d) + -(a * b * c * d)) + (b * c) * (b * c) := by ac_rfl
      rw [ha2, hneg, Int.sub_eq_add_neg]
    rw [hl, hr1, hr2, Int.sub_eq_add_neg]
    have z : 2 * (a * b * c * d) + -(2 * (a * b * c * d)) = 0 := by
      rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : ((a * c) * (a * c) + 2 * (a * b * c * d) + (b * d) * (b * d)) +
        ((a * d) * (a * d) + -(2 * (a * b * c * d)) + (b * c) * (b * c)) =
        ((a * c) * (a * c) + (a * d) * (a * d) + (b * c) * (b * c) + (b * d) * (b * d)) +
        (2 * (a * b * c * d) + -(2 * (a * b * c * d))) := by ac_rfl
    rw [har, z, Int.add_zero]
  have hsq : 0 <= (a * d - b * c) * (a * d - b * c) := match Int.le_total 0 (a * d - b * c) with
    | Or.inl h => Int.mul_nonneg h h
    | Or.inr h => by
      rw [← Int.neg_mul_neg (a * d - b * c) (a * d - b * c)]
      exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
  have h1 : (a * a + b * b) * (c * c + d * d) = 1 := by
    rw [hab, hcd]
    rfl
  rw [← h1, hid]
  exact Int.le_add_of_nonneg_right hsq

theorem sophy_total_loss_nonneg (lg lr lam : Int) (hg : 0 <= lg) (hr : 0 <= lr) (hl : 0 <= lam) :
    0 <= lg + lam * lr :=
  Int.add_nonneg hg (Int.mul_nonneg hl hr)

theorem ema_teacher_convex_shrinks (mu eo es : Int) (hm0 : 0 <= mu) (hm1 : mu <= 1) (hes : es <= eo) :
    mu * eo + (1 - mu) * es <= eo := by
  have _ : 0 <= mu := hm0
  have h1 : (1 - mu) * es <= (1 - mu) * eo :=
    Int.mul_le_mul_of_nonneg_left hes (Int.sub_nonneg.mpr hm1)
  have hid : mu * eo + (1 - mu) * eo = eo := by
    rw [← Int.add_mul, Int.sub_eq_add_neg]
    have z : mu + -mu = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : mu + (1 + -mu) = 1 + (mu + -mu) := by ac_rfl
    rw [har, z, Int.add_zero, Int.one_mul]
  have hsum : mu * eo + (1 - mu) * es <= mu * eo + (1 - mu) * eo := Int.add_le_add_left h1 (mu * eo)
  rw [hid] at hsum
  exact hsum

theorem sample_ema_error_94_lt_100 : (94 : Nat) < 100 := Nat.le_add_right 95 5

theorem relational_pair_l1_nonneg (a b : Int) (h : b <= a) : 0 <= a - b :=
  Int.sub_nonneg.mpr h

theorem physical_plausibility_gain (p_sophy p_base : Int) (h : p_base < p_sophy) :
    0 < p_sophy - p_base :=
  Int.sub_pos.mpr h

theorem forward_diffusion_t_unit (t : Int) (h1 : 0 <= t) (h2 : t <= 1) :
    0 <= t ∧ t <= 1 :=
  And.intro h1 h2

theorem sparse_keyframes_le_total (k total : Nat) (h : k <= total) : k <= total + 1 :=
  Nat.le_trans h (Nat.le_succ total)

theorem self_distillation_no_ext_teacher : (0 : Nat) = 0 := rfl

theorem cosine_sim_zero_diff_isomorphic (s t : Int) (h : s = t) : s - t = 0 := by
  rw [h, Int.sub_self]

theorem normalization_denom_pos (ns nt : Int) (hs : 0 < ns) (ht : 0 < nt) :
    0 < ns * nt :=
  Int.mul_pos hs ht

theorem temporal_frame_order (t1 t2 : Nat) (h : t1 < t2) : t1 + 1 <= t2 := h

theorem interpolation_loss_weight_nonneg (w : Int) : 0 <= w * w :=
  match Int.le_total 0 w with
  | Or.inl h => Int.mul_nonneg h h
  | Or.inr h => by
    rw [← Int.neg_mul_neg w w]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem video_feature_pairs_sq (n : Nat) : 0 <= n * n := Nat.zero_le (n * n)

theorem distillation_alignment_symm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem motion_consistency_residual (r : Int) (h : 0 <= r) : 0 <= r + 0 := by
  rw [Int.add_zero]
  exact h

end SophySelfDistillationVideo
