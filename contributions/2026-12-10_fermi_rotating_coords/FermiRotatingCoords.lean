namespace FermiRotatingCoords

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem lorentz_pythagorean_345 :
    (5 : Int) * 5 - 3 * 3 = 4 * 4 := rfl

theorem proper_accel_orthogonal :
    (5 : Int) * 3 - 3 * 5 = 0 := rfl

theorem antisymmetric_quad_zero_2d (w v1 v2 : Int) :
    v1 * (-w * v2) + v2 * (w * v1) = 0 := by
  have g1 : v1 * (-w * v2) = -(w * v1 * v2) := by
    rw [Int.neg_mul, Int.mul_neg]
    have ha : v1 * (w * v2) = w * v1 * v2 := by ac_rfl
    rw [ha]
  have g2 : v2 * (w * v1) = w * v1 * v2 := by ac_rfl
  rw [g1, g2, Int.add_left_neg]

theorem spatial_norm_sq_nonneg (x1 x2 x3 : Int) :
    0 <= x1 * x1 + x2 * x2 + x3 * x3 :=
  Int.add_nonneg (Int.add_nonneg (sq_nonneg x1) (sq_nonneg x2)) (sq_nonneg x3)

theorem tetrad_signature_sum : (1 : Int) - 1 - 1 - 1 = -2 := rfl

theorem fermi_time_coord_nonneg (c tau : Int) (hc : 0 <= c) (ht : 0 <= tau) :
    0 <= c * tau :=
  Int.mul_nonneg hc ht

theorem angular_tensor_diag_zero (w : Int) (h : w = -w) :
    w + w = 0 := by
  have g : w + (-w) = 0 := Int.add_right_neg w
  have g2 : w + w = w + (-w) := congrArg (fun z => w + z) h
  rw [g] at g2
  exact g2

theorem minkowski_spacetime_dim : (1 : Nat) + 3 = 4 := rfl

theorem spatial_frame_dim : (1 : Nat) + 1 + 1 = 3 := rfl

theorem proper_accel_magnitude_pos (a1 a2 a3 : Int) (h : 0 < a1) :
    0 < a1 * a1 + a2 * a2 + a3 * a3 :=
  Int.lt_of_lt_of_le (Int.mul_pos h h)
    (Int.le_trans (Int.le_add_of_nonneg_right (sq_nonneg a2)) (Int.le_add_of_nonneg_right (sq_nonneg a3)))

theorem metric_inverse_identity (g gi : Int) (h : g = gi) :
    g - gi = 0 := by
  rw [h, Int.sub_self]

theorem coriolis_rotation_comm (a b : Int) :
    a * b = b * a :=
  Int.mul_comm a b

theorem weak_curvature_order_step (n : Nat) : n < n + 1 := Nat.lt_succ_self n

theorem frame_index_bounded (i : Nat) (hi : i < 4) :
    0 < 4 - i :=
  Nat.sub_pos_of_lt hi

theorem light_speed_positive (c : Int) (hc : 0 < c) :
    0 < c * c :=
  Int.mul_pos hc hc

theorem worldline_parameter_shift (t1 t2 : Int) (h : t1 <= t2) :
    0 <= t2 - t1 :=
  Int.sub_nonneg_of_le h

theorem curvature_riemann_assoc (r1 r2 r3 : Int) :
    (r1 + r2) + r3 = r1 + (r2 + r3) :=
  Int.add_assoc r1 r2 r3

theorem geodesic_zero_acceleration : (0 : Int) * 0 = 0 := rfl

theorem earth_frame_coordinate_sum (x y z : Int) :
    x + y + z = z + x + y := by
  ac_rfl

theorem orthonormal_dot_zero (u v : Int) (h : u + v = 0) :
    v + u = 0 := by
  rw [Int.add_comm, h]

end FermiRotatingCoords
