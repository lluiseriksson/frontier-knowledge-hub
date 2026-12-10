namespace PiezoelectricCEigenvalue

theorem cleared_c_eigen_energy (l4 : Int) :
    3 * l4 - 4 * l4 = -l4 := by
  have e : 3 * l4 - 4 * l4 = (3 - 4) * l4 := (Int.sub_mul 3 4 l4).symm
  rw [e, show (3 : Int) - 4 = -1 by rfl, Int.neg_mul, Int.one_mul]

theorem optimal_uv_norm_partition (l2 : Int) :
    1 * l2 + 2 * l2 = 3 * l2 := by
  rw [← Int.add_mul]
  rfl

theorem coercive_quartic_minus_cubic (r m : Int)
    (hm : 4 * m <= r) (hr : 0 <= r) :
    0 <= r * r * r * r - 4 * m * (r * r * r) := by
  have h1 : 0 <= r - 4 * m := Int.sub_nonneg_of_le hm
  have hr3 : 0 <= r * r * r := Int.mul_nonneg (Int.mul_nonneg hr hr) hr
  have hp : 0 <= (r - 4 * m) * (r * r * r) := Int.mul_nonneg h1 hr3
  rw [Int.sub_mul] at hp
  have e1 : r * (r * r * r) = r * r * r * r := by ac_rfl
  rw [← e1]
  exact hp

theorem euler_homogeneity_deg_three (u gv : Int) :
    u + 2 * gv = u + gv + gv := by
  rw [Int.two_mul, Int.add_assoc]

theorem piezoelectric_symmetry_swap (aijk aikj : Int) (h : aijk = aikj) :
    aijk - aikj = 0 := by
  rw [h, Int.sub_self]

theorem c_eigen_norm_unit_sum (ux uy vx vy : Int)
    (h1 : ux + uy = 1) (h2 : vx + vy = 1) :
    (ux + uy) + (vx + vy) = 2 := by
  rw [h1, h2]
  rfl

theorem trust_region_radius_nonneg (del : Int) (h : 1 <= del) :
    0 < del :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) h

theorem lambda_fourth_neg_value (l4 : Int) (h : 0 < l4) :
    -l4 < 0 := by
  have ht := Int.add_lt_add_right h (-l4)
  rw [Int.zero_add, Int.add_right_neg] at ht
  exact ht

theorem norm_sq_sum_nonneg (nu nv : Int) (hu : 0 <= nu) (hv : 0 <= nv) :
    0 <= nu + nv :=
  Int.add_nonneg hu hv

theorem shift_hessian_psd_margin (sig mu : Int) (h : mu <= sig) :
    0 <= sig - mu :=
  Int.sub_nonneg_of_le h

theorem tensor_multilinear_scale (c a : Int) :
    (c * a) + (c * a) = c * (a + a) :=
  (Int.mul_add c a a).symm

theorem cubic_form_sign_flip (val : Int) :
    -(val) + val = 0 :=
  Int.add_left_neg val

theorem quadratic_step_descent (m0 m1 : Int) (h : m1 <= m0) :
    0 <= m0 - m1 :=
  Int.sub_nonneg_of_le h

theorem gradient_norm_zero_stationary (g : Int) (h : g = 0) :
    g * g = 0 := by
  rw [h, Int.mul_zero]

theorem eigenvalue_upper_majorant (l m : Int) (h : l <= m) :
    l + 1 <= m + 1 :=
  Int.add_le_add_right h 1

theorem quartic_sublevel_compact_radius (r rmax : Int)
    (hr : 0 <= r) (hrm : r <= rmax) :
    r * r <= rmax * rmax :=
  Int.mul_le_mul hrm hrm hr (Int.le_trans hr hrm)

theorem cleared_stationarity_u : (1 : Int) * 2 - 2 * 1 = 0 := rfl

theorem cleared_stationarity_v : (1 : Int) - 1 = 0 := rfl

theorem symmetric_trace_diag_add (a b : Int) :
    a + b = b + a :=
  Int.add_comm a b

theorem zero_tensor_eigenvalue : (0 : Int) * 0 * 0 = 0 := rfl

end PiezoelectricCEigenvalue
