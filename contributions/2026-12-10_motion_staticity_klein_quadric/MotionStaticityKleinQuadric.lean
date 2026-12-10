namespace MotionStaticityKleinQuadric

theorem motion_staticity_three_four_five : (3 : Int) * 3 + 4 * 4 = 5 * 5 := rfl

theorem dirac_quadruple_sphere : (3 : Int) * 3 + 4 * 4 + 12 * 12 = 13 * 13 := rfl

theorem weak_value_lorentz_triple : (5 : Int) * 5 - 4 * 4 = 3 * 3 := rfl

theorem weierstrass_sphere_identity (t : Int) :
    (2 * t) * (2 * t) + (1 - t * t) * (1 - t * t) = (1 + t * t) * (1 + t * t) := by
  have hl : (1 - t * t) * (1 - t * t) = 1 - 2 * (t * t) + (t * t) * (t * t) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.one_mul, Int.mul_one]
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_neg]
    have h2 : -(t * t) + -(t * t) = -(2 * (t * t)) := by rw [← Int.neg_add, ← Int.two_mul]
    have ha : (1 + -(t * t)) + (-(t * t) + (t * t) * (t * t)) =
        1 + (-(t * t) + -(t * t)) + (t * t) * (t * t) := by ac_rfl
    rw [ha, h2]
  have hr : (1 + t * t) * (1 + t * t) = 1 + 2 * (t * t) + (t * t) * (t * t) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.one_mul, Int.mul_one]
    have h2 : t * t + t * t = 2 * (t * t) := (Int.two_mul (t * t)).symm
    have ha : (1 + t * t) + (t * t + (t * t) * (t * t)) =
        1 + (t * t + t * t) + (t * t) * (t * t) := by ac_rfl
    rw [ha, h2]
  rw [hl, hr]
  rw [Int.sub_eq_add_neg]
  have p : (2 * t) * (2 * t) = 2 * (2 * (t * t)) := by ac_rfl
  rw [p, Int.two_mul (2 * (t * t))]
  have z : -(2 * (t * t)) + 2 * (t * t) = 0 := by
    rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
  have har :
      (2 * (t * t) + 2 * (t * t)) + (1 + -(2 * (t * t)) + (t * t) * (t * t)) =
      1 + 2 * (t * t) + (-(2 * (t * t)) + 2 * (t * t)) + (t * t) * (t * t) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem complex_mul_norm_sq (a b c d : Int) :
    (a * c - b * d) * (a * c - b * d) + (a * d + b * c) * (a * d + b * c) =
    (a * a + b * b) * (c * c + d * d) := by
  have h1 : (a * c - b * d) * (a * c - b * d) =
      (a * c) * (a * c) - 2 * ((a * c) * (b * d)) + (b * d) * (b * d) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_neg]
    have hc : (b * d) * (a * c) = (a * c) * (b * d) := by ac_rfl
    have h2 : -( (a * c) * (b * d) ) + -( (b * d) * (a * c) ) = -(2 * ((a * c) * (b * d))) := by
      rw [hc, ← Int.neg_add, ← Int.two_mul]
    have ha : ((a * c) * (a * c) + -((a * c) * (b * d))) + (-((b * d) * (a * c)) + (b * d) * (b * d)) =
        (a * c) * (a * c) + (-((a * c) * (b * d)) + -((b * d) * (a * c))) + (b * d) * (b * d) := by ac_rfl
    rw [ha, h2]
  have h2 : (a * d + b * c) * (a * d + b * c) =
      (a * d) * (a * d) + 2 * ((a * c) * (b * d)) + (b * c) * (b * c) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have hc1 : (a * d) * (b * c) = (a * c) * (b * d) := by ac_rfl
    have hc2 : (b * c) * (a * d) = (a * c) * (b * d) := by ac_rfl
    rw [hc1, hc2]
    have hs : (a * c) * (b * d) + (a * c) * (b * d) = 2 * ((a * c) * (b * d)) :=
      (Int.two_mul ((a * c) * (b * d))).symm
    have ha : ((a * d) * (a * d) + (a * c) * (b * d)) + ((a * c) * (b * d) + (b * c) * (b * c)) =
        (a * d) * (a * d) + ((a * c) * (b * d) + (a * c) * (b * d)) + (b * c) * (b * c) := by ac_rfl
    rw [ha, hs]
  rw [h1, h2, Int.sub_eq_add_neg]
  have z : -(2 * ((a * c) * (b * d))) + 2 * ((a * c) * (b * d)) = 0 := by
    rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
  have hr : (a * a + b * b) * (c * c + d * d) =
      (a * c) * (a * c) + (b * d) * (b * d) + (a * d) * (a * d) + (b * c) * (b * c) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have p1 : (a * a) * (c * c) = (a * c) * (a * c) := by ac_rfl
    have p2 : (b * b) * (d * d) = (b * d) * (b * d) := by ac_rfl
    have p3 : (a * a) * (d * d) = (a * d) * (a * d) := by ac_rfl
    have p4 : (b * b) * (c * c) = (b * c) * (b * c) := by ac_rfl
    rw [p1, p2, p3, p4]
    ac_rfl
  have hl :
      ((a * c) * (a * c) + -(2 * ((a * c) * (b * d))) + (b * d) * (b * d)) +
        ((a * d) * (a * d) + 2 * ((a * c) * (b * d)) + (b * c) * (b * c)) =
      (a * c) * (a * c) + (b * d) * (b * d) + (a * d) * (a * d) + (b * c) * (b * c) +
        (-(2 * ((a * c) * (b * d))) + 2 * ((a * c) * (b * d))) := by ac_rfl
  rw [hl, z, Int.add_zero, hr]

theorem gamma_basis_count : (3 : Nat) + 2 = 5 := rfl

theorem redshift_reciprocity_zero (r : Int) :
    r - r = 0 :=
  Int.sub_self r

theorem horizon_light_pole (d2 : Int) (h : d2 = 1) :
    1 - d2 = 0 := by
  rw [h, Int.sub_self]

theorem staticity_upper_bound (d2 s2 : Int) (hd : 0 <= d2) (h : d2 + s2 = 1) :
    s2 <= 1 := by
  have h1 : s2 <= d2 + s2 := Int.le_add_of_nonneg_left hd
  rw [h] at h1
  exact h1

theorem spin_plane_dim_six : (2 : Nat) + 4 = 6 := rfl

theorem causal_diamond_curvature_nonneg (t : Int) :
    0 <= t * t := by
  match Int.le_total 0 t with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn := Int.neg_nonneg_of_nonpos h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem proper_time_lapse_pos (n w : Int) (hn : 0 < n) (hw : 0 < w) :
    0 < n * w :=
  Int.mul_pos hn hw

theorem gauss_bonnet_angle_sum (a b : Int) :
    a + b = b + a :=
  Int.add_comm a b

theorem spin_channel_sum_le_one (p1 p2 : Int) (h : p1 + p2 <= 1) :
    0 <= 1 - (p1 + p2) :=
  Int.sub_nonneg_of_le h

theorem killing_energy_monotone (e1 e2 : Int) (h : e1 <= e2) :
    0 <= e2 - e1 :=
  Int.sub_nonneg_of_le h

theorem dirac_four_spinor_components : (1 : Nat) + 1 + 1 + 1 = 4 := rfl

theorem klein_quadric_dim_shift (k : Nat) :
    k < k + 1 :=
  Nat.lt_succ_self k

theorem anomalous_moment_kernel (m1 m2 : Int) (h : m1 < m2) :
    0 < m2 - m1 :=
  Int.sub_pos_of_lt h

theorem euclidean_period_pos (b : Nat) :
    0 < b + 1 :=
  Nat.succ_pos b

theorem metric_gauge_shift (g s : Int) :
    (g + s) - s = g :=
  Int.add_sub_cancel g s

end MotionStaticityKleinQuadric
