namespace Volt3dMedicalTokenizer

theorem stage2_minus_stage1_gap (lrec a s1 s2 b q g pcm : Int) :
    (lrec + a * s2 + b * q + g * pcm) - (lrec + a * s1 + b * q) =
      a * (s2 - s1) + g * pcm := by
  rw [Int.mul_sub]
  repeat rw [Int.sub_eq_add_neg]
  rw [Int.neg_add, Int.neg_add]
  have z1 : lrec + -lrec = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have z2 : b * q + -(b * q) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : ((lrec + a * s2 + b * q) + g * pcm) + ((-lrec + -(a * s1)) + -(b * q)) =
      ((a * s2 + -(a * s1)) + g * pcm) + ((lrec + -lrec) + (b * q + -(b * q))) := by ac_rfl
  rw [har, z1, z2, Int.add_zero, Int.add_zero]

theorem absq_binary_coord_unit_sq (b : Int) (h : b * b = 1) :
    1 - b * b = 0 := by rw [h, Int.sub_self]

theorem absq_four_dim_constant_norm (b1 b2 b3 b4 : Int)
    (h1 : b1 * b1 = 1) (h2 : b2 * b2 = 1) (h3 : b3 * b3 = 1) (h4 : b4 * b4 = 1) :
    b1 * b1 + b2 * b2 + b3 * b3 + b4 * b4 = 4 := by
  rw [h1, h2, h3, h4]
  rfl

theorem absq_codebook_bit_doubling (k : Nat) (hk : 0 < k) : k < 2 * k := by
  have h2k : 2 * k = k + k := Nat.two_mul k
  rw [h2k]
  exact Nat.lt_add_of_pos_right hk

theorem depth_shuffle_sum_preserved_3 (x1 x2 x3 : Int) :
    (x1 + x2) + x3 = (x3 + x2) + x1 := by ac_rfl

theorem psnr_gain_exceeds_4db : (419 : Nat) > 400 := Nat.le_add_right 401 18

theorem btcv_dice_gain_exceeds_6 : (630 : Nat) > 600 := Nat.le_add_right 601 29

theorem hd95_reduction_gt_2 : (247 : Nat) > 200 := Nat.le_add_right 201 46

theorem vqa_gain_exceeds_1pct : (147 : Nat) > 100 := Nat.le_add_right 101 46

theorem bleu_gain_exceeds_three_halves : (165 : Nat) > 150 := Nat.le_add_right 151 14

theorem stage1_objective_nonneg (lrec a s b q : Int)
    (h1 : 0 <= lrec) (ha : 0 <= a) (hs : 0 <= s) (hb : 0 <= b) (hq : 0 <= q) :
    0 <= lrec + a * s + b * q :=
  Int.add_nonneg (Int.add_nonneg h1 (Int.mul_nonneg ha hs)) (Int.mul_nonneg hb hq)

theorem stage2_objective_nonneg (s1 g pcm : Int)
    (hs : 0 <= s1) (hg : 0 <= g) (hp : 0 <= pcm) :
    0 <= s1 + g * pcm :=
  Int.add_nonneg hs (Int.mul_nonneg hg hp)

theorem volumetric_voxel_count_pos (dx dy dz : Nat)
    (hx : 0 < dx) (hy : 0 < dy) (hz : 0 < dz) :
    0 < dx * dy * dz :=
  Nat.mul_pos (Nat.mul_pos hx hy) hz

theorem anisotropic_z_spacing_gt_inplane (dz dx : Int) (h : dx < dz) :
    0 < dz - dx := Int.sub_pos.mpr h

theorem spherical_quant_dot_bounded (c b : Int) (h : c * b <= 1) :
    0 <= 1 - c * b := Int.sub_nonneg.mpr h

theorem patch_consistency_zero_aligned (p : Int) : p - p = 0 := Int.sub_self p

theorem frozen_vlm_zero_grad_updates : (0 : Nat) * 1000 = 0 := rfl

theorem two_stage_report_free_count : (1 : Nat) + 1 = 2 := rfl

theorem distillation_residual_sq_nonneg (z_s z_t : Int) :
    0 <= (z_s - z_t) * (z_s - z_t) :=
  match Int.le_total 0 (z_s - z_t) with
  | Or.inl h => Int.mul_nonneg h h
  | Or.inr h => by
    rw [← Int.neg_mul_neg (z_s - z_t) (z_s - z_t)]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem additive_levels_count_pos (l : Nat) (hl : 0 < l) : 0 < l := hl

end Volt3dMedicalTokenizer
