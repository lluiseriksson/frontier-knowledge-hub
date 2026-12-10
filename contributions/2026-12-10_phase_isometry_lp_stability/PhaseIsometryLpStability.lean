namespace PhaseIsometryLpStability

theorem radial_half_epsilon_bound (nf nx eps : Int)
    (h1 : 2 * nf - 2 * nx <= eps) (h2 : -(2 * nf - 2 * nx) <= eps) :
    2 * nf - 2 * nx <= eps ∧ 2 * nx - 2 * nf <= eps := by
  have hflip : -(2 * nf - 2 * nx) = 2 * nx - 2 * nf := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    exact Int.add_comm (-(2 * nf)) (2 * nx)
  rw [hflip] at h2
  exact ⟨h1, h2⟩

theorem l2_uniform_convexity_modulus (u v : Int) :
    4 * (u * u + v * v) - (u + v) * (u + v) - (u - v) * (u - v) = 2 * (u * u + v * v) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  have e1 : v * u = u * v := Int.mul_comm v u
  rw [e1]
  have e4 : 4 * (u * u) + 4 * (v * v) = (u * u + u * u + u * u + u * u) + (v * v + v * v + v * v + v * v) := by
    rw [show (4 : Int) = 1 + 1 + 1 + 1 by rfl]
    simp only [Int.add_mul, Int.one_mul]
  have e2 : 2 * (u * u) + 2 * (v * v) = u * u + u * u + (v * v + v * v) := by
    rw [Int.two_mul (u * u), Int.two_mul (v * v)]
  rw [e4, e2]
  simp only [Int.neg_add, Int.neg_neg]
  have grp : (u * u + u * u + u * u + u * u + (v * v + v * v + v * v + v * v) +
      (-(u * u) + -(u * v) + (-(u * v) + -(v * v))) +
      (-(u * u) + u * v + (u * v + -(v * v)))) =
      (u * u + u * u + (v * v + v * v)) +
      ((u * u + -(u * u)) + (u * u + -(u * u))) +
      ((v * v + -(v * v)) + (v * v + -(v * v))) +
      ((u * v + -(u * v)) + (u * v + -(u * v))) := by ac_rfl
  rw [grp]
  simp only [Int.add_right_neg, Int.add_zero]

theorem holder_conjugate_exponents (p q d : Int) (h : p + q = d) :
    d - p = q := by
  rw [← h, Int.add_comm, Int.add_sub_cancel]

theorem sorted_defect_symm (mf m mf2 m2 : Int)
    (h1 : mf = m) (h2 : mf2 = m2) :
    (mf - m) + (mf2 - m2) = 0 := by
  rw [h1, h2, Int.sub_self, Int.sub_self, Int.add_zero]

theorem pythagorean_three_four_five : (3 : Nat) * 3 + 4 * 4 = 5 * 5 := rfl

theorem phase_isometry_exact_zero (s d : Int) (h : s = d) :
    s - d = 0 := by
  rw [h, Int.sub_self]

theorem clarkson_min_le_half (a b : Int) (h : a <= 1) (hb : b <= 1) :
    a + b <= 2 := by
  have ht := Int.add_le_add h hb
  rw [show (1 : Int) + 1 = 2 by rfl] at ht
  exact ht

theorem epsilon_nonneg_defect (e : Int) (he : 0 <= e) :
    0 <= 2 * e :=
  Int.mul_nonneg (Int.le.intro 2 rfl) he

theorem parallelogram_norm_identity (a b : Int) :
    (a + b) * (a + b) + (a - b) * (a - b) = 2 * (a * a) + 2 * (b * b) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  have e1 : b * a = a * b := Int.mul_comm b a
  rw [e1, Int.two_mul (a * a), Int.two_mul (b * b)]
  have e : a * a + a * b + (a * b + b * b) + (a * a + -(a * b) + (-(a * b) + b * b)) =
      a * a + a * a + (b * b + b * b) + ((a * b + -(a * b)) + (a * b + -(a * b))) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem uniform_convexity_slack (s1 s2 : Int) (h : s1 <= s2) :
    0 <= s2 - s1 :=
  Int.sub_nonneg_of_le h

theorem scaling_homogeneity_pos (t d : Int) (ht : 0 <= t) (hd : 0 <= d) :
    0 <= t * d :=
  Int.mul_nonneg ht hd

theorem triangle_ineq_phase (x y z : Int) (h : x <= y + z) :
    x + 0 <= y + z := by
  rw [Int.add_zero]
  exact h

theorem unit_sphere_norm_one : (1 : Int) * 1 = 1 := rfl

theorem banach_completeness_cauchy (e1 e2 : Int) (h : e2 <= e1) :
    0 <= e1 - e2 :=
  Int.sub_nonneg_of_le h

theorem phase_reflection_sign (x : Int) :
    (-x) + x = 0 :=
  Int.add_left_neg x

theorem lp_exponent_gt_one (p : Int) (hp : 2 <= p) :
    1 < p :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hp

theorem norm_difference_antisym (a b : Int) :
    (a - b) + (b - a) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have e : a + -b + (b + -a) = (a + -a) + (b + -b) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_right_neg, Int.add_zero]

theorem zero_fixes_zero_defect : (0 : Int) - 0 = 0 := rfl

theorem half_norm_bound_double (a b : Int) (h : 2 * a <= b) :
    0 <= b - 2 * a :=
  Int.sub_nonneg_of_le h

theorem orthogonal_unit_dot_zero : (3 : Int) * (-4) + 4 * 3 = 0 := rfl

end PhaseIsometryLpStability
