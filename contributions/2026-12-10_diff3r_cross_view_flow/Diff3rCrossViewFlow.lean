namespace Diff3rCrossViewFlow

theorem flow_euler_exact_recovery (ztilde zclean om t : Int)
    (hs : t + om = 1) :
    (om * ztilde + t * zclean) + om * (zclean - ztilde) = zclean := by
  rw [Int.mul_sub]
  have har :
      (om * ztilde + t * zclean) + (om * zclean - om * ztilde) =
      (om * ztilde + -om * ztilde) + (t * zclean + om * zclean) := by
    rw [Int.sub_eq_add_neg, Int.neg_mul]
    ac_rfl
  rw [har]
  have hz : om * ztilde + (-om) * ztilde = 0 := by
    rw [← Int.add_mul, ← Int.sub_eq_add_neg, Int.sub_self, Int.zero_mul]
  have hc : t * zclean + om * zclean = (t + om) * zclean := (Int.add_mul t om zclean).symm
  rw [hz, Int.zero_add, hc, hs, Int.one_mul]

theorem flow_velocity_endpoint_diff (zc zt : Int) :
    zt + (zc - zt) = zc := by
  rw [Int.sub_eq_add_neg, Int.add_comm zc (-zt)]
  have har : zt + (-zt + zc) = (zt + -zt) + zc := (Int.add_assoc zt (-zt) zc).symm
  have hz : zt + -zt = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [har, hz, Int.zero_add]

theorem adaptive_ratio_threshold_pass (om2 v2 tau2 z2 : Int)
    (hz : 0 < z2) (h : om2 * v2 < tau2 * z2) :
    0 < tau2 * z2 - om2 * v2 := by
  have _hz := hz
  exact Int.sub_pos_of_lt h

theorem flow_loss_sq_nonneg (d : Int) :
    0 <= d * d := by
  match Int.le_total 0 d with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn := Int.neg_nonneg_of_nonpos h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem ray_plucker_offset_linear (h0 w r : Int) :
    (h0 + w * r) - w * r = h0 :=
  Int.add_sub_cancel h0 (w * r)

theorem source_target_concat_dims (vs vt : Nat) :
    vs + vt = vt + vs :=
  Nat.add_comm vs vt

theorem clean_distractor_contrast_gap (sc sd : Int) (h : sd < sc) :
    0 < sc - sd :=
  Int.sub_pos_of_lt h

theorem remaining_time_complement (t om : Int) (h : t + om = 1) :
    1 - t = om := by
  rw [← h, Int.add_comm t om, Int.add_sub_cancel]

theorem zero_mask_padding_idempotent (z : Int) :
    z + 0 = z :=
  Int.add_zero z

theorem noise_interpolation_endpoint_zero (zc : Int) :
    1 * zc + 0 = zc := by
  rw [Int.one_mul, Int.add_zero]

theorem adaptive_step_count_reduction (j n : Nat) (h : j <= n) :
    0 <= n - j := by
  have _h := h
  exact Nat.zero_le (n - j)

theorem attention_bias_shift (s1 s2 b : Int) (h : s1 <= s2) :
    s1 + b <= s2 + b :=
  Int.add_le_add_right h b

theorem view_count_positive (v : Nat) :
    0 < v + 1 :=
  Nat.succ_pos v

theorem static_feature_preservation (f1 f2 : Int) (h : f1 = f2) :
    f1 - f2 = 0 := by
  rw [h, Int.sub_self]

theorem velocity_scale_associative (a b c : Int) :
    (a * b) * c = a * (b * c) :=
  Int.mul_assoc a b c

theorem token_channel_product_pos (v t c : Nat)
    (hv : 0 < v) (ht : 0 < t) (hc : 0 < c) :
    0 < v * (t * c) :=
  Nat.mul_pos hv (Nat.mul_pos ht hc)

theorem distractor_mask_binary_cap : (1 : Nat) + 0 = 1 := rfl

theorem sample_step_pos (s : Nat) :
    s < s + 1 :=
  Nat.lt_succ_self s

theorem flow_midpoint_double : (1 : Int) + 1 = 2 := rfl

theorem contrastive_pos_pair_order (p1 p2 : Nat) (h : p1 <= p2) :
    p1 <= p2 + 1 :=
  Nat.le_trans h (Nat.le_succ p2)

end Diff3rCrossViewFlow
