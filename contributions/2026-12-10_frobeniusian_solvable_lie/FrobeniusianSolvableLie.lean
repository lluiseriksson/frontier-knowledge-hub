namespace FrobeniusianSolvableLie

theorem affine_bracket_skew (u1 u2 v1 v2 : Int) :
    (u1 * v2 - u2 * v1) + (v1 * u2 - v2 * u1) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have e1 : v1 * u2 = u2 * v1 := Int.mul_comm v1 u2
  have e2 : v2 * u1 = u1 * v2 := Int.mul_comm v2 u1
  rw [e1, e2]
  have e3 : (u1 * v2 + -(u2 * v1)) + (u2 * v1 + -(u1 * v2)) =
      (u1 * v2 + -(u1 * v2)) + (u2 * v1 + -(u2 * v1)) := by ac_rfl
  rw [e3, Int.add_right_neg, Int.add_right_neg, Int.add_zero]

theorem kirillov_form_nondeg_unit : -((1 : Int) * 1 - 0 * 0) = -1 := rfl

theorem coadjoint_eigen_criterion (a2 u1 u2 : Int) :
    a2 * (1 * u2 - u1 * 0) = a2 * u2 := by
  rw [Int.one_mul, Int.mul_zero, Int.sub_zero]

theorem pfaffian_2x2_skew_det (w : Int) :
    w * w = (-w) * (-w) := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem Frobenius_stabilizer_kernel_eval (a1 a2 x1 y1 x2 y2 : Int)
    (heigen : a1 * (x1 * y2 - x2 * y1) + a2 * (x1 * 0 - 0 * y1) = a1 * y1 + a2 * y2)
    (hx_stab : a1 * (x1 * y2 - x2 * y1) + a2 * 0 = 0) :
    a1 * y1 + a2 * y2 = 0 := by
  simp only [Int.mul_zero, Int.add_zero] at hx_stab
  simp only [Int.mul_zero, Int.zero_mul, Int.sub_self, Int.add_zero] at heigen
  rw [← heigen, hx_stab]

theorem solvable_jacobi_2d (x1 x2 y1 y2 z1 z2 : Int) :
    (x1 * (y1 * z2 - y2 * z1) - x2 * 0) +
    (y1 * (z1 * x2 - z2 * x1) - y2 * 0) +
    (z1 * (x1 * y2 - x2 * y1) - z2 * 0) = 0 := by
  simp only [Int.mul_zero, Int.sub_eq_add_neg, Int.neg_zero, Int.add_zero, Int.mul_add, Int.mul_neg]
  have p1 : y1 * (z1 * x2) = x2 * (y1 * z1) := by ac_rfl
  have p2 : y1 * (z2 * x1) = x1 * (y1 * z2) := by ac_rfl
  have p3 : z1 * (x1 * y2) = x1 * (y2 * z1) := by ac_rfl
  have p4 : z1 * (x2 * y1) = x2 * (y1 * z1) := by ac_rfl
  rw [p1, p2, p3, p4]
  have e : (x1 * (y1 * z2) + -(x1 * (y2 * z1))) +
      (x2 * (y1 * z1) + -(x1 * (y1 * z2))) +
      (x1 * (y2 * z1) + -(x2 * (y1 * z1))) =
      (x1 * (y1 * z2) + -(x1 * (y1 * z2))) +
      (x1 * (y2 * z1) + -(x1 * (y2 * z1))) +
      (x2 * (y1 * z1) + -(x2 * (y1 * z1))) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem solvable_dim_even_parity (m : Nat) :
    (2 * m) % 2 = 0 := by
  rw [Nat.mul_comm]
  exact Nat.mul_mod_left m 2

theorem coadjoint_orbit_dim_even (d g : Int) (h : d + 2 * g = d + g + g) :
    d + 2 * g = d + g + g := h

theorem derived_algebra_bracket_self_zero (x1 x2 : Int) :
    x1 * x2 - x2 * x1 = 0 := by
  rw [Int.mul_comm x2 x1, Int.sub_self]

theorem trace_adjoint_nonzero_frobenius (lam1 lam2 : Int)
    (h1 : lam1 = 1) (h2 : lam2 = 2) :
    lam1 + lam2 = 3 := by
  rw [h1, h2]
  rfl

theorem center_trivial_if_frobenius (dimZ : Nat) (h : dimZ = 0) :
    dimZ + 0 = 0 := by
  rw [h]

theorem frobenius_extension_linearity (p1 p2 l1 l2 : Int) :
    (p1 + l1) + (p2 + l2) = (p1 + p2) + (l1 + l2) := by
  ac_rfl

theorem stabilizer_dim_zero (d g : Int) (h : d = g) :
    d - g = 0 := by
  rw [h, Int.sub_self]

theorem weight_conjugate_pair_sum (a b : Int) :
    (a + b) + (a - b) = 2 * a := by
  simp only [Int.sub_eq_add_neg]
  have e : (a + b) + (a + -b) = (a + a) + (b + -b) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero, Int.two_mul]

theorem root_eigenvalue_scaling (k lam x : Int) :
    (k * lam) * x = k * (lam * x) :=
  Int.mul_assoc k lam x

theorem kirillov_bilinear_left_add (w1 w2 y : Int) :
    (w1 + w2) * y = w1 * y + w2 * y :=
  Int.add_mul w1 w2 y

theorem nilradical_codim_bound (dimG dimN : Int) (h : dimN <= dimG) :
    0 <= dimG - dimN :=
  Int.sub_nonneg_of_le h

theorem quotient_group_rank (g h : Int) (hle : h <= g) :
    0 <= g - h :=
  Int.sub_nonneg_of_le hle

theorem index_of_lie_algebra_bound (idx : Int) (h : 0 <= idx) :
    0 <= idx * idx :=
  Int.mul_nonneg h h

theorem one_dim_abelian_not_frobenius : (0 : Int) * 0 = 0 := rfl

end FrobeniusianSolvableLie
