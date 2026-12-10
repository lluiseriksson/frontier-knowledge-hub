namespace CrossbowCrossGated4d

theorem zero_gate_preserves_frozen (z ca : Int) :
    z + 0 * ca = z := by
  rw [Int.zero_mul, Int.add_zero]

theorem gated_residual_diff (z g ca : Int) :
    (z + g * ca) - z = g * ca := by
  rw [Int.add_comm z (g * ca), Int.add_sub_cancel]

theorem residual_norm_scaling (g ca : Int) :
    (g * ca) * (g * ca) = (g * g) * (ca * ca) := by
  ac_rfl

theorem multiscale_concat_dim (d : Nat) :
    d + d + d = 3 * d := by
  rw [Nat.mul_comm 3 d, Nat.mul_succ, Nat.mul_succ, Nat.mul_one]

theorem stride_token_ratio_square (n k : Nat) :
    (k * n) * (k * n) = (k * k) * (n * n) := by
  ac_rfl

theorem low_rank_parameter_saving (in_d out_d r : Nat)
    (hr : r * (in_d + out_d) < in_d * out_d) :
    r * in_d + r * out_d < in_d * out_d := by
  rw [← Nat.mul_add]
  exact hr

theorem frozen_decoder_invariant (q d : Int) (h : q = d) :
    q - d = 0 := by
  rw [h, Int.sub_self]

theorem cross_attention_residual_nonneg (a : Int) :
    0 <= a * a := by
  match Int.le_total 0 a with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn := Int.neg_nonneg_of_nonpos h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem gate_magnitude_bounded (g : Int) (h1 : -1 <= g) (h2 : g <= 1) :
    g * g <= 1 := by
  match Int.le_total 0 g with
  | Or.inl hp =>
    have hm := Int.mul_le_mul h2 h2 hp (Int.le.intro 1 rfl : (0 : Int) <= 1)
    rw [Int.one_mul] at hm
    exact hm
  | Or.inr hn =>
    have hnn := Int.neg_nonneg_of_nonpos hn
    have hle1 : -g <= 1 := by
      have hsub := Int.neg_le_neg h1
      exact hsub
    have hm := Int.mul_le_mul hle1 hle1 hnn (Int.le.intro 1 rfl : (0 : Int) <= 1)
    rw [Int.neg_mul_neg, Int.one_mul] at hm
    exact hm

theorem layer_blocks_advance (l : Nat) :
    l < l + 1 :=
  Nat.lt_succ_self l

theorem three_vit_tap_indices : (7 : Nat) < 15 ∧ (15 : Nat) < 23 :=
  And.intro (Nat.le_add_right 8 7) (Nat.le_add_right 16 7)

theorem spatio_temporal_query_sum (a b c : Nat) :
    (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem boundary_depth_margin (d1 d2 : Int) (h : d1 < d2) :
    0 < d2 - d1 :=
  Int.sub_pos_of_lt h

theorem point_map_coordinate_shift (x s : Int) :
    (x + s) - s = x :=
  Int.add_sub_cancel x s

theorem high_res_token_pos (h w : Nat) (hh : 0 < h) (hw : 0 < w) :
    0 < h * w :=
  Nat.mul_pos hh hw

theorem layernorm_mean_shift (m : Int) :
    m - m = 0 :=
  Int.sub_self m

theorem adapter_frames_comm (t1 t2 : Nat) :
    t1 + t2 = t2 + t1 :=
  Nat.add_comm t1 t2

theorem depth_scale_factor_pos (k : Int) (hk : 0 < k) :
    0 < 2 * k :=
  Int.mul_pos (Int.le.intro 1 rfl : (0 : Int) < 2) hk

theorem projection_dim_nonzero : (0 : Nat) < 3072 := Nat.succ_pos 3071

theorem refinement_step_monotone (r1 r2 : Nat) (h : r1 <= r2) :
    r1 <= r2 + 1 :=
  Nat.le_trans h (Nat.le_succ r2)

end CrossbowCrossGated4d
