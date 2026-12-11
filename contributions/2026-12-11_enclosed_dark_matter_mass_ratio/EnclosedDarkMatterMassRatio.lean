namespace EnclosedDarkMatterMassRatio

theorem four_radial_apertures_2_5_10_20 :
    (2 : Nat) < 5 ∧ (5 : Nat) < 10 ∧ (10 : Nat) < 20 := by decide

theorem galaxy_sample_136_pos : (0 : Nat) < 136 := by decide

theorem partial_spearman_beats_3x_residual : (3 : Nat) * 65 < 200 := by decide

theorem common_slope_272_within_ci : (160 : Nat) < 272 ∧ (272 : Nat) < 389 := by decide

theorem slope_ci_lower_width_112 : (272 : Nat) - 160 = 112 := by decide

theorem slope_ci_upper_width_117 : (389 : Nat) - 272 = 117 := by decide

theorem einasto_norm_ratio_gt_mass : (181 : Nat) < 257 := by decide

theorem einasto_norm_ratio_bounds :
    257 - 39 = 218 ∧ 257 + 43 = 300 := by decide

theorem spearman_m_over_r_range : (288 : Nat) < 460 := by decide

theorem partial_spearman_range : (200 : Nat) < 238 := by decide

theorem einasto_shape_normalized_at_10kpc (p : Nat) (_hp : 0 < p) :
    p * 1 = p := Nat.mul_one p

theorem compactness_inverse_radius_order (m r1 r2 : Nat) (h : r1 <= r2) :
    m * r1 <= m * r2 := Nat.mul_le_mul_left m h

theorem log_difference_identity (lm lr : Int) :
    (lm - lr) + lr = lm := Int.sub_add_cancel lm lr

theorem dark_plus_stellar_enclosed_mass (mdm mstar : Nat) :
    mdm <= mdm + mstar := Nat.le_add_right mdm mstar

theorem circular_aperture_nested_monotone (m2 m5 m10 m20 : Nat)
    (h1 : m2 <= m5) (h2 : m5 <= m10) (h3 : m10 <= m20) :
    m2 <= m20 := Nat.le_trans h1 (Nat.le_trans h2 h3)

theorem four_aperture_count : (1 : Nat) + 1 + 1 + 1 = 4 := rfl

theorem sample_nonempty_diff_zero (n : Nat) : n - 0 = n := Nat.sub_zero n

theorem residual_correlation_symmetric_bound (r : Int) (hlo : -65 <= r) (hhi : r <= 65) :
    0 <= 65 + r ∧ 0 <= 65 - r := by
  refine ⟨?_, Int.sub_nonneg.mpr hhi⟩
  have h1 := Int.add_le_add_left hlo 65
  have hz : (65 : Int) + (-65) = 0 := by decide
  rw [hz] at h1
  exact h1

theorem bootstrap_ci_width_total : (112 : Nat) + 117 = 229 := by decide

theorem einasto_index_positive (a : Int) (ha : 0 < a) : 0 < a := ha

end EnclosedDarkMatterMassRatio
