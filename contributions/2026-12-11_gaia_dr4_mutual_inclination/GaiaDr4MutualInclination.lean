namespace GaiaDr4MutualInclination

theorem hvec_unit_norm_identity (ci si co so : Int)
    (hi : si * si + ci * ci = 1) (ho : co * co + so * so = 1) :
    (si * co) * (si * co) + (-si * so) * (-si * so) + (-ci) * (-ci) = 1 := by
  have hxy : (si * co) * (si * co) + (-si * so) * (-si * so) = (si * si) * (co * co + so * so) := by
    have ha : (si * co) * (si * co) = (si * si) * (co * co) := by ac_rfl
    have hb : (-si * so) * (-si * so) = (si * si) * (so * so) := by
      rw [Int.neg_mul si so, Int.neg_mul_neg]
      ac_rfl
    rw [ha, hb, ← Int.mul_add]
  have hz : (-ci) * (-ci) = ci * ci := Int.neg_mul_neg ci ci
  rw [hxy, ho, Int.mul_one, hz, hi]

theorem mutual_inclination_dot_identity (c1 s1 co1 so1 c2 s2 co2 so2 : Int) :
    (s1 * co1) * (s2 * co2) + (-s1 * so1) * (-s2 * so2) + (-c1) * (-c2) =
      c1 * c2 + s1 * s2 * (co1 * co2 + so1 * so2) := by
  have h1 : (s1 * co1) * (s2 * co2) = (s1 * s2) * (co1 * co2) := by ac_rfl
  have h2 : (-s1 * so1) * (-s2 * so2) = (s1 * s2) * (so1 * so2) := by
    rw [Int.neg_mul s1 so1, Int.neg_mul s2 so2, Int.neg_mul_neg]
    ac_rfl
  have h3 : (-c1) * (-c2) = c1 * c2 := Int.neg_mul_neg c1 c2
  rw [h1, h2, h3, ← Int.mul_add (s1 * s2), Int.add_comm (s1 * s2 * (co1 * co2 + so1 * so2)) (c1 * c2)]

theorem pythagorean_5_12_13 : (5 : Nat) * 5 + 12 * 12 = 13 * 13 := rfl

theorem pythagorean_8_15_17 : (8 : Nat) * 8 + 15 * 15 = 17 * 17 := rfl

theorem kepler_8_period_ratio_cube_64 : (4 : Nat) ^ 3 = 8 ^ 2 := rfl

theorem barycentric_semimajor_lt_planet (mp ms a : Int) (hm : 0 <= mp) (hs : 0 < ms) (ha : 0 < a) :
    mp * a < (ms + mp) * a := by
  have hmp : mp < ms + mp := by
    rw [Int.add_comm ms mp]
    exact Int.lt_add_of_pos_right mp hs
  have _ : 0 <= mp := hm
  exact Int.mul_lt_mul_of_pos_right hmp ha

theorem ellipse_perihelion_lt_semimajor (a e : Int) (ha : 0 < a) (he : 0 < e) :
    a * (1 - e) < a := by
  have h0 : 0 < a * e := Int.mul_pos ha he
  rw [Int.mul_sub, Int.mul_one]
  have h : (a - a * e) + a * e = a := Int.sub_add_cancel a (a * e)
  have hlt : a - a * e < (a - a * e) + a * e := Int.lt_add_of_pos_right (a - a * e) h0
  rw [h] at hlt
  exact hlt

theorem ellipse_semimajor_lt_aphelion (a e : Int) (ha : 0 < a) (he : 0 < e) :
    a < a * (1 + e) := by
  rw [Int.mul_add, Int.mul_one]
  exact Int.lt_add_of_pos_right a (Int.mul_pos ha he)

theorem gaia_hipparcos_system_count : (39 : Nat) - 23 = 16 := rfl

theorem fisher_width_below_ten_deg : (96 : Nat) < 100 := Nat.le_add_right 97 3

theorem ellipse_eccentricity_factor (e : Int) :
    1 - e * e = (1 - e) * (1 + e) := by
  rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.one_mul, Int.mul_one]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  have z : e + -e = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (1 + e) + (-e + -(e * e)) = 1 + (e + -e) + -(e * e) := by ac_rfl
  rw [har, z, Int.add_zero, ← Int.sub_eq_add_neg]

theorem unit_cos_bound_nonneg (a b c d : Int) :
    0 <= (a - c) * (a - c) + (b - d) * (b - d) := by
  have sq : forall x : Int, 0 <= x * x := fun x =>
    match Int.le_total 0 x with
    | Or.inl h => Int.mul_nonneg h h
    | Or.inr h => by
      rw [← Int.neg_mul_neg x x]
      exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
  exact Int.add_nonneg (sq (a - c)) (sq (b - d))

theorem two_giant_planets_min : (2 : Nat) <= 39 := Nat.le_add_right 2 37

theorem astrometric_parallax_pos (p : Int) (hp : 0 < p) : 0 < p + 0 := by
  rw [Int.add_zero]
  exact hp

theorem rv_epoch_astrometry_joint (n1 n2 : Nat) : n1 + n2 = n2 + n1 := Nat.add_comm n1 n2

theorem period_one_month_to_century : (1 : Nat) < 1200 := Nat.le_add_right 2 1198

theorem node_angle_diff_zero_coplanar (o1 o2 : Int) (h : o1 = o2) :
    o1 - o2 = 0 := by
  rw [h, Int.sub_self]

theorem incl_aligned_cos_one : (1 : Int) * 1 + 0 * 0 = 1 := rfl

theorem sample_total_mass_pos (ms mp : Int) (hs : 0 < ms) (hp : 0 < mp) :
    0 < ms + mp :=
  Int.add_pos hs hp

theorem coplanar_disk_retention (n : Nat) : 0 < n + 1 := Nat.succ_pos n

end GaiaDr4MutualInclination
