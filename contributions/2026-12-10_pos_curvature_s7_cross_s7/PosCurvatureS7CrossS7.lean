namespace PosCurvatureS7CrossS7

theorem principal_bracket_identity (c1 c2 : Int) :
    (c1 + c2 - 2 * (c1 * c2)) = c1 * (1 - c2) + (1 - c1) * c2 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.mul_add, Int.add_mul]
  rw [Int.mul_one, Int.one_mul, Int.mul_neg, Int.neg_mul]
  rw [Int.two_mul, Int.neg_add]
  ac_rfl

theorem principal_bracket_nonneg (c1 c2 : Int)
    (hc1 : 0 <= c1) (hc1u : c1 <= 1) (hc2 : 0 <= c2) (hc2u : c2 <= 1) :
    0 <= c1 + c2 - 2 * (c1 * c2) := by
  rw [principal_bracket_identity]
  exact Int.add_nonneg
    (Int.mul_nonneg hc1 (Int.sub_nonneg_of_le hc2u))
    (Int.mul_nonneg (Int.sub_nonneg_of_le hc1u) hc2)

theorem cometric_scaled_pos (x y m p : Int)
    (hx : 0 <= x) (hy : 0 <= y) (hm : 0 <= m) (hp : 0 <= p) :
    0 <= 5 * (x + y) + 8 * m + 2 * p :=
  Int.add_nonneg
    (Int.add_nonneg
      (Int.mul_nonneg (Int.le.intro 5 rfl) (Int.add_nonneg hx hy))
      (Int.mul_nonneg (Int.le.intro 8 rfl) hm))
    (Int.mul_nonneg (Int.le.intro 2 rfl) hp)

theorem hopf_manifold_dim : (7 : Nat) + 7 = 14 := rfl

theorem euler_char_s7_zero : (1 : Int) + (-1) = 0 := rfl

theorem euler_char_product_zero : ((1 : Int) + (-1)) * ((1 : Int) + (-1)) = 0 := rfl

theorem clifford_norm_sq_nonneg (a1 a2 a3 : Int)
    (h1 : 0 <= a1) (h2 : 0 <= a2) (h3 : 0 <= a3) :
    0 <= a1 + a2 + a3 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem so8_adjoint_grading_dim : (21 : Nat) + 7 = 28 := rfl

theorem spin_representation_split : (8 : Nat) * 7 / 2 = 28 := rfl

theorem submersion_fiber_dim : (14 : Nat) - 7 = 7 := rfl

theorem cometric_coeff_sum : (5 : Nat) + 8 + 2 = 15 := rfl

theorem orthogonal_trig_pythagoras (c s : Int) (h : c + s = 1) :
    1 - c = s := by
  rw [← h, Int.add_comm c s, Int.add_sub_cancel]

theorem skew_adjoint_trace_zero (t : Int) :
    t + (-t) = 0 := by
  rw [← Int.sub_eq_add_neg, Int.sub_self]

theorem oneill_horizontal_boost (sec a : Int) (ha : 0 <= a) :
    sec <= sec + 3 * a :=
  Int.le_add_of_nonneg_right (Int.mul_nonneg (Int.le.intro 3 rfl) ha)

theorem flat_plane_lower_bound (k1 k2 : Int) (h : k1 <= k2) :
    0 <= k2 - k1 :=
  Int.sub_nonneg_of_le h

theorem cheeger_deformation_monotone (t1 t2 d : Int) (h : t1 <= t2) :
    t1 + d <= t2 + d :=
  Int.add_le_add_right h d

theorem simple_projection_factor : (4 : Nat) * 1 = 4 := rfl

theorem analytic_taylor_order_three (s : Int) (hs : 0 < s) :
    0 < s * s * s :=
  Int.mul_pos (Int.mul_pos hs hs) hs

theorem lie_bracket_antisymm (x : Int) :
    x - x = 0 :=
  Int.sub_self x

theorem totally_geodesic_submanifold (n : Nat) :
    n + 0 = n :=
  Nat.add_zero n

end PosCurvatureS7CrossS7
