namespace QuaoarGravityDifferentiation

theorem mixing_fraction_sum_one (x1 x2 : Int) (h : x1 + x2 = 1) :
    1 - x1 = x2 := by
  rw [← h, Int.add_comm x1 x2, Int.add_sub_cancel]

theorem flattening_ellipsoid_order (a c : Int) (h : c <= a) :
    0 <= a - c :=
  Int.sub_nonneg_of_le h

theorem j2_oblateness_positive (c ab : Int) (h : ab < 2 * c) :
    0 < 2 * c - ab :=
  Int.sub_pos_of_lt h

theorem c22_triaxial_nonneg (a b : Int) (h : a <= b) :
    0 <= b - a :=
  Int.sub_nonneg_of_le h

theorem differentiation_convex_step (x0 xs d : Int)
    (hx0 : 0 <= x0) (hxs : 0 <= xs) (hd : 0 <= d) :
    0 <= x0 + d * xs :=
  Int.add_nonneg hx0 (Int.mul_nonneg hd hxs)

theorem density_harmonic_sandwich (r_lo r_eff r_hi : Int)
    (h1 : r_lo <= r_eff) (h2 : r_eff <= r_hi) :
    r_lo <= r_hi :=
  Int.le_trans h1 h2

theorem hydrostatic_moment_pos (m r : Int) (hm : 0 < m) (hr : 0 < r) :
    0 < m * (r * r) :=
  Int.mul_pos hm (Int.mul_pos hr hr)

theorem reference_radius_pos : (0 : Int) < 549 := Int.le.intro 548 rfl

theorem angular_velocity_sq_nonneg (w : Int) :
    0 <= w * w := by
  match Int.le_total 0 w with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn := Int.neg_nonneg_of_nonpos h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem rock_ice_mass_conservation (mr mi m : Int) (h : mr + mi = m) :
    m - mr = mi := by
  rw [← h, Int.add_comm mr mi, Int.add_sub_cancel]

theorem triaxial_volume_positive (a b c : Int) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) :
    0 < a * b * c :=
  Int.mul_pos (Int.mul_pos ha hb) hc

theorem principal_inertia_ordering (a b c : Int) (h1 : a <= b) (h2 : b <= c) :
    a <= c :=
  Int.le_trans h1 h2

theorem degree_two_harmonic_count : (1 : Nat) + 1 = 2 := rfl

theorem orbital_resonance_ratio : (3 : Nat) + 4 = 7 := rfl

theorem segment_interpolation_bounds (z : Int) (hz0 : 0 <= z) (hz1 : z <= 1) :
    0 <= z * (1 - z) :=
  Int.mul_nonneg hz0 (Int.sub_nonneg_of_le hz1)

theorem shell_thickness_nonneg (r1 r2 : Int) (h : r1 <= r2) :
    0 <= r2 - r1 :=
  Int.sub_nonneg_of_le h

theorem mass_coordinate_range (q : Nat) (hq : q <= 100) :
    0 <= 100 - q := by
  have _hq := hq
  exact Nat.zero_le (100 - q)

theorem gravity_potential_shift (p d : Int) :
    (p + d) - d = p :=
  Int.add_sub_cancel p d

theorem nonhydrostatic_support_gap (s1 s2 : Int) (h : s1 <= s2) :
    s1 + 1 <= s2 + 1 :=
  Int.add_le_add_right h 1

theorem zero_triaxiality_limit (a : Int) :
    a - a = 0 :=
  Int.sub_self a

end QuaoarGravityDifferentiation
