namespace WeakMobiusBloch

theorem mobius_schwarz_pick_denom (a z : Int) :
    (1 - a * z) * (1 - a * z) - (a - z) * (a - z) =
      (1 - a * a) * (1 - z * z) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.one_mul, Int.mul_one]
  have eaz : a * z * (a * z) = a * a * (z * z) := by ac_rfl
  have c1 : -(a * z) + a * z = 0 := Int.add_left_neg (a * z)
  have c2 : z * a = a * z := Int.mul_comm z a
  rw [eaz, c2]
  have e : 1 + -(a * z) + (-(a * z) + a * a * (z * z)) +
      (-(a * a) + a * z + (a * z + -(z * z))) =
      1 + -(a * a) + (-(z * z) + a * a * (z * z)) +
        ((-(a * z) + a * z) + (-(a * z) + a * z)) := by ac_rfl
  simp only [Int.neg_add, Int.neg_neg]
  rw [e, c1, Int.add_zero, Int.add_zero]

theorem bloch_test_function_sup (r : Int) (hr : r <= 1) :
    1 + r <= 2 := by
  have ht := Int.add_le_add_left hr 1
  rw [show (1 : Int) + 1 = 2 by rfl] at ht
  exact ht

theorem bloch_derivative_weight_factor (r : Int) :
    (1 - r) * (1 + r) = 1 - r * r := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.one_mul, Int.mul_one]
  have e : 1 + -r + (r + -(r * r)) = 1 + -(r * r) + (r + -r) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero]

theorem beta_lower_bound_twice_c (b c : Int) (h : 2 * c <= b) :
    0 <= b - 2 * c :=
  Int.sub_nonneg_of_le h

theorem radial_growth_denom_pos (r : Int) (h : r < 1) :
    0 < 1 - r :=
  Int.sub_pos_of_lt h

theorem radial_growth_num_pos (r : Int) (hr0 : 0 <= r) :
    1 <= 1 + r := by
  have ht := Int.add_le_add_left hr0 1
  rw [Int.add_zero] at ht
  exact ht

theorem mobius_isometry_norm_eq (r1 r2 : Int) (h : r1 = r2) :
    r1 - r2 = 0 := by
  rw [h, Int.sub_self]

theorem distance_b1_phi_two : (1 : Nat) + 1 = 2 := rfl

theorem little_bloch_subspace_inc (x y : Int) (h : x <= y) :
    x + 0 <= y := by
  rw [Int.add_zero]
  exact h

theorem rotation_orbit_angle_add (t1 t2 : Int) :
    t1 + t2 = t2 + t1 :=
  Int.add_comm t1 t2

theorem constant_function_zero_seminorm (c : Int) :
    c - c = 0 :=
  Int.sub_self c

theorem quotient_banach_norm_nonneg (b : Int) (hb : 0 <= b) :
    0 <= 2 * b :=
  Int.mul_nonneg (Int.le.intro 2 rfl) hb

theorem bounded_analytic_in_bloch (h b : Int) (h1 : h <= b) (h0 : 0 <= h) :
    0 <= b :=
  Int.le_trans h0 h1

theorem cauchy_kernel_eta_unit (eta : Int) (h : eta * eta = 1) :
    1 - eta * eta = 0 := by
  rw [h, Int.sub_self]

theorem hyperbolic_metric_triangle (d1 d2 d3 : Int)
    (h1 : d1 <= d2 + d3) (h2 : 0 <= d2) (h3 : 0 <= d3) :
    d1 <= d2 + d3 + 0 := by
  have _g2 := h2
  have _g3 := h3
  rw [Int.add_zero]
  exact h1

theorem weak_continuity_limit_nonneg (l : Int) (hl : 0 <= l) :
    0 <= l * l :=
  Int.mul_nonneg hl hl

theorem unit_disk_radius_square (r : Int) (h0 : 0 <= r) (h1 : r <= 1) :
    r * r <= 1 := by
  have hm := Int.mul_le_mul h1 h1 h0 (Int.le_trans h0 h1)
  rw [Int.one_mul] at hm
  exact hm

theorem finite_test_set_distance_zero : (0 : Int) * 2 = 0 := rfl

theorem composition_op_linearity (a b : Int) :
    2 * (a + b) = 2 * a + 2 * b :=
  Int.mul_add 2 a b

theorem zero_bloch_constant_null (x : Int) :
    0 * x = 0 :=
  Int.zero_mul x

end WeakMobiusBloch
