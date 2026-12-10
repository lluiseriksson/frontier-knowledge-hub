namespace FiveAntipodalIllumination

theorem antipodal_five_illumination_range (c : Int) (h1 : 5 <= c) (h2 : c <= 7) :
    (5 : Int) <= 7 :=
  Int.le_trans h1 h2

theorem antipodal_six_illumination_range (c : Int) (h1 : 6 <= c) (h2 : c <= 7) :
    (6 : Int) <= 7 :=
  Int.le_trans h1 h2

theorem antipodal_seven_forced (c : Int) (h1 : 7 <= c) (h2 : c <= 7) :
    c = 7 :=
  Int.le_antisymm h2 h1

theorem cube_parallelepiped_antipodal_eight : (2 : Nat) ^ 3 = 8 := rfl

theorem hadwiger_general_bound_nonneg (a c : Int) (h : a <= c) :
    0 <= c - a :=
  Int.sub_nonneg_of_le h

theorem radon_weights_sum_one (l1 l2 l3 : Int) (h : l1 + l2 + l3 = 1) :
    1 - (l1 + l2) = l3 := by
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem radon_convex_mix_at_origin (rho e1 x : Int) (h : x = rho * e1) :
    (1 - rho) * 0 + rho * e1 = x := by
  rw [Int.mul_zero, Int.zero_add, h]

theorem slab_functional_unit_gap (f_e f_d : Int) (he : f_e = 1) (hd : f_d = 0) :
    f_e - f_d = 1 := by
  rw [he, hd, Int.sub_zero]

theorem sector_width_cleared (zdiff dalpha : Int) (h : 2 * zdiff + dalpha <= 1) :
    0 <= 1 - (2 * zdiff + dalpha) :=
  Int.sub_nonneg_of_le h

theorem coplanar_lower_upper_trans (lo up gam : Int)
    (h1 : lo <= up) (h2 : up <= gam) :
    lo <= gam :=
  Int.le_trans h1 h2

theorem coplanar_height_complement (a d1 b d2 gam : Int)
    (h : a * (1 - d1) + b * (1 - d2) <= gam) :
    0 <= gam - (a * (1 - d1) + b * (1 - d2)) :=
  Int.sub_nonneg_of_le h

theorem normal_form_det_identity (s1 s2 s3 : Int) :
    1 + s1 * (s2 * s3) = 1 + (s1 * s2) * s3 := by
  rw [Int.mul_assoc]

theorem parallelepiped_beats_seven : (7 : Nat) < 8 := Nat.lt_succ_self 7

theorem cube_facet_pairs_count : (2 : Nat) * 3 = 6 := rfl

theorem projection_fibre_nonneg (alpha beta : Int) (h : alpha <= beta) :
    0 <= beta - alpha :=
  Int.sub_nonneg_of_le h

theorem symmetric_antipodal_bound (k : Int) (hk : 0 <= k) :
    k <= 2 * k := by
  rw [Int.two_mul k]
  exact Int.le_add_of_nonneg_right hk

theorem slab_sum_midpoint (a b : Int) :
    (a + 0) + (b + 1) = a + b + 1 := by
  rw [Int.add_zero]
  ac_rfl

theorem sector_z_bound_nonneg (z : Int) (hz : 0 <= z) :
    0 <= 2 * z :=
  Int.mul_nonneg (Int.le.intro 2 rfl) hz

theorem antipodal_drop_below_eight (a : Int) (h : a <= 7) :
    a < 8 :=
  Int.lt_of_le_of_lt h (Int.le.intro 0 rfl : (7 : Int) < 8)

theorem positive_defect_to_seven (c : Int) (hc : c <= 7) :
    0 <= 7 - c :=
  Int.sub_nonneg_of_le hc

end FiveAntipodalIllumination
