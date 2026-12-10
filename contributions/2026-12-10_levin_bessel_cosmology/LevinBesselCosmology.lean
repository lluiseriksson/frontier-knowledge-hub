namespace LevinBesselCosmology

theorem collocation_ftc_boundary (fb fa p0b p1b p0a p1a : Int)
    (hb : p0b - p1b = fb) (ha : p0a - p1a = fa) :
    (p0b - p1b) - (p0a - p1a) = fb - fa := by
  rw [hb, ha]

theorem spline_partition_unity_weights (w p0 p1 : Int)
    (h : p0 + p1 = 1) :
    w * p0 + w * p1 = w := by
  rw [← Int.mul_add, h, Int.mul_one]

theorem odd_moment_symmetric_zero (w x : Int) :
    w * x + w * (-x) = 0 := by
  rw [Int.mul_neg, ← Int.sub_eq_add_neg, Int.sub_self]

theorem levin_interval_midpoint_length (a b : Int) (h : a < b) :
    0 < b - a :=
  Int.sub_pos_of_lt h

theorem simpson_weight_sum_scale (s : Int) :
    s + 4 * s + s = 6 * s := by
  have h5 : s + 4 * s = 5 * s := by
    have p5 : (5 : Int) = 1 + 4 := rfl
    rw [p5, Int.add_mul, Int.one_mul]
  have h6 : 5 * s + s = 6 * s := by
    have p6 : (6 : Int) = 5 + 1 := rfl
    rw [p6, Int.add_mul, Int.one_mul]
  rw [h5, h6]

theorem bessel_product_count_max : (1 : Nat) <= 3 ∧ (2 : Nat) <= 3 ∧ (3 : Nat) <= 3 :=
  And.intro (Nat.le_add_right 1 2) (And.intro (Nat.le_add_right 2 1) (Nat.le_refl 3))

theorem spherical_bessel_deg_bound (n : Nat) :
    n <= n + 1 :=
  Nat.le_succ n

theorem precomputed_quadrature_reuse (n k : Nat) (h : n <= k) :
    n <= k + 1 :=
  Nat.le_trans h (Nat.le_succ k)

theorem chebyshev_node_count_pos (c : Nat) :
    0 < c + 1 :=
  Nat.succ_pos c

theorem integrand_linearity_scale (c i1 i2 : Int) :
    c * (i1 + i2) = c * i1 + c * i2 :=
  Int.mul_add c i1 i2

theorem interval_bisection_nonneg (a b : Nat) (h : a <= b) :
    0 <= b - a := by
  have _h := h
  exact Nat.zero_le (b - a)

theorem ode_matrix_dim_three_bessel : (2 : Nat) * 2 * 2 = 8 := rfl

theorem redshift_bin_width_pos (z1 z2 : Int) (h : z1 < z2) :
    0 < z2 - z1 :=
  Int.sub_pos_of_lt h

theorem cl_limber_prefactor_pos (k2 : Int) (hk : 0 < k2) :
    0 < 2 * k2 :=
  Int.mul_pos (Int.le.intro 1 rfl : (0 : Int) < 2) hk

theorem spline_moment_deg_three : (0 : Nat) + 1 + 2 + 3 = 6 := rfl

theorem quadrature_node_order_comm (a b : Int) :
    a + b = b + a :=
  Int.add_comm a b

theorem boundary_eval_self_zero (x : Int) :
    x - x = 0 :=
  Int.sub_self x

theorem multipole_count_pos (l : Nat) :
    0 < l + 1 :=
  Nat.succ_pos l

theorem fisher_autodiff_shift (f df : Int) :
    (f + df) - df = f :=
  Int.add_sub_cancel f df

theorem covariance_eval_steps (m1 m2 : Nat) (h : m1 < m2) :
    0 < m2 - m1 :=
  Nat.sub_pos_of_lt h

end LevinBesselCosmology
