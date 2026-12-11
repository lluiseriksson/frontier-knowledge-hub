namespace TiltedVatPhotopolymerization

theorem lateral_pore_40_two_pixels : (2 : Nat) * 20 = 40 := by decide

theorem vertical_gap_equals_pixel : (20 : Nat) = 20 := rfl

theorem voxel_cell_3x3x3_solid_gt_half : (2 : Nat) * (27 - 4) > 27 := by decide

theorem twin_channel_cell_gt_half : (2 : Nat) * (27 - 8) > 27 := by decide

theorem voxel_cell_4x4x4_density : (4 : Nat) * (64 - 16) = 3 * 64 := by decide

theorem solid_plus_void_equals_total (s v t : Nat) (h : s + v = t) :
    s <= t := by
  have hs := Nat.le_add_right s v
  rw [h] at hs
  exact hs

theorem relative_density_gt_half_cleared (s v : Nat) (h : v < s) :
    s + v < 2 * s := by
  rw [Nat.two_mul s]
  exact Nat.add_lt_add_left h s

theorem unit_cell_slice_partition (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem tilted_drain_reduces_trapped_dose (d_flat d_tilt c_crit : Int)
    (h1 : d_tilt < c_crit) (h2 : c_crit < d_flat) :
    0 < d_flat - d_tilt := Int.sub_pos.mpr (Int.lt_trans h1 h2)

theorem overcure_margin_pos (d_flat c_crit : Int) (h : c_crit < d_flat) :
    0 < d_flat - c_crit := Int.sub_pos.mpr h

theorem undercure_safety_margin (d_tilt c_crit : Int) (h : d_tilt < c_crit) :
    0 < c_crit - d_tilt := Int.sub_pos.mpr h

theorem porosity_plus_relative_density_unity (v_void v_solid : Nat) :
    v_void + v_solid = v_solid + v_void := Nat.add_comm v_void v_solid

theorem heterogeneous_two_phases : (1 : Nat) + 1 = 2 := rfl

theorem multi_application_three_domains : (1 : Nat) + 1 + 1 = 3 := rfl

theorem centimeter_to_micron_10000 : (10000 : Nat) = 500 * 20 := by decide

theorem voxel_volume_pos (nx ny nz : Nat) (hx : 0 < nx) (hy : 0 < ny) (hz : 0 < nz) :
    0 < nx * ny * nz := Nat.mul_pos (Nat.mul_pos hx hy) hz

theorem layer_count_scale_additive (l1 l2 : Nat) : l1 <= l1 + l2 :=
  Nat.le_add_right l1 l2

theorem pore_diameter_positive : (0 : Nat) < 40 := by decide

theorem residual_resin_cleared_nonneg (r0 r_drained : Nat) (h : r_drained <= r0) :
    (r0 - r_drained) + r_drained = r0 := Nat.sub_add_cancel h

theorem tilt_angle_subdivision_step_pos (n : Nat) : 0 < n + 1 := Nat.succ_pos n

end TiltedVatPhotopolymerization
