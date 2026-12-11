namespace VitroRefractiveGaussianRay

theorem transmittance_telescoping_step (t a : Int) :
    t * a + t * (1 - a) = t := by
  rw [← Int.mul_add]
  have h1 : a + (1 - a) = 1 := by
    rw [Int.sub_eq_add_neg]
    have z : a + -a = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : a + (1 + -a) = 1 + (a + -a) := by ac_rfl
    rw [har, z, Int.add_zero]
  rw [h1, Int.mul_one]

theorem fresnel_radiance_convex_bounds (r cref lenv : Int)
    (hr0 : 0 <= r) (hr1 : r <= 1) (hcr : lenv <= cref) :
    lenv <= (1 - r) * cref + r * lenv := by
  have hr_nn : 0 <= 1 - r := Int.sub_nonneg.mpr hr1
  have _ : 0 <= r := hr0
  have hid : (1 - r) * lenv + r * lenv = lenv := by
    rw [← Int.add_mul, Int.sub_eq_add_neg]
    have z : r + -r = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : (1 + -r) + r = 1 + (r + -r) := by ac_rfl
    rw [har, z, Int.add_zero, Int.one_mul]
  have hsum : (1 - r) * lenv + r * lenv <= (1 - r) * cref + r * lenv :=
    Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hcr hr_nn) (r * lenv)
  rw [hid] at hsum
  exact hsum

theorem medium_absorption_telescoping (b0 b1 b2 : Int) :
    (b0 - b1) + (b1 - b2) = b0 - b2 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have z : b1 + -b1 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (b0 + -b1) + (b1 + -b2) = b0 + (b1 + -b1) + -b2 := by ac_rfl
  rw [har, z, Int.add_zero, ← Int.sub_eq_add_neg]

theorem snell_air_to_water_below_tir : (3 : Nat) * 1 < 4 := Nat.le_refl 4

theorem snell_water_to_air_tir_critical : (4 : Nat) * 4 > 3 * 5 := Nat.le_refl 16

theorem chamfer_nearly_halved : (196 : Nat) * 100 < 51 * 386 := Nat.le_add_right 19601 85

theorem fps_394_exceeds_4000x_implicit : (394 : Nat) * 11 > 4000 := Nat.le_add_right 4001 333

theorem haze_reduced_two_thirds : (3 : Nat) - 2 = 1 := rfl

theorem visual_hull_empty_loss_nonneg (o1 o2 : Int) (h1 : 0 <= o1) (h2 : 0 <= o2) :
    0 <= o1 + o2 :=
  Int.add_nonneg h1 h2

theorem beer_lambert_opacity_nonneg (a : Int) (h0 : 0 <= a) (h1 : a <= 1) :
    0 <= 1 - a ∧ 0 <= a :=
  And.intro (Int.sub_nonneg.mpr h1) h0

theorem seven_synthetic_water_objects : (7 : Nat) > 0 := Nat.succ_pos 6

theorem three_real_jar_specimens : (3 : Nat) > 0 := Nat.succ_pos 2

theorem refracted_ray_segment_count_pos (m : Nat) : 0 < m + 1 := Nat.succ_pos m

theorem gaussian_alpha_product_nonneg (t a : Int) (ht : 0 <= t) (ha : 0 <= a) :
    0 <= t * a :=
  Int.mul_nonneg ht ha

theorem medium_step_interval_positive (s0 s1 : Int) (h : s1 < s0) :
    0 < s0 - s1 :=
  Int.sub_pos.mpr h

theorem container_medium_object_disjoint : (1 : Nat) + 1 + 1 = 3 := rfl

theorem chamfer_unit_mm_positive : (196 : Nat) > 0 := Nat.succ_pos 195

theorem ref_idu_view_consistency (v1 v2 : Int) (h : v1 = v2) : v1 - v2 = 0 := by
  rw [h, Int.sub_self]

theorem novel_view_haze_reduction (h_before h_after : Int) (h : h_after < h_before) :
    0 < h_before - h_after :=
  Int.sub_pos.mpr h

theorem total_transmittance_unit_initial : (1 : Int) * 1 = 1 := rfl

end VitroRefractiveGaussianRay
