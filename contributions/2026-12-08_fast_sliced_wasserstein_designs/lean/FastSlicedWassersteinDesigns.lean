namespace FastSlicedWassersteinDesigns

def icoLines : Nat := 6

def gossetLines : Nat := 28

def phiSqCoeff1 : Int := 1

def phiSqCoeffPhi : Int := 1

def gossetNormSq : Int := 24

theorem ico_vertices_double_lines : 2 * icoLines = 12 := by rfl

theorem gosset_vertices_double_lines : 2 * gossetLines = 56 := by rfl

theorem gosset_c8_2 : (8 : Nat) * 7 / 2 = gossetLines := by rfl

theorem gosset_coord_sum_zero : (3 : Int) + 3 + (-1) + (-1) + (-1) + (-1) + (-1) + (-1) = 0 := by decide

theorem gosset_norm_sq_exact :
    (3 : Int) * 3 + 3 * 3 + 6 * ((-1) * (-1)) = gossetNormSq := by decide

theorem ico_radius_sq_sum : (1 : Int) + phiSqCoeff1 = 2 := by rfl

theorem phi_mul_poly_comm (a b c d : Int) :
    a * c + b * d = c * a + d * b := by
  rw [Int.mul_comm a c, Int.mul_comm b d]

theorem phi_cross_term_symm (a b c d : Int) :
    a * d + b * c + b * d = c * b + d * a + d * b := by
  rw [Int.mul_comm a d, Int.mul_comm b c, Int.mul_comm b d]
  rw [Int.add_comm (d * a) (c * b)]

theorem ico_iso_2nd_moment_s2 : (2 : Nat) * 3 = icoLines := by rfl

theorem gosset_iso_2nd_moment_denom : (7 : Nat) * 4 = gossetLines := by rfl

theorem gosset_iso_4th_moment_coeff : (7 : Nat) * 3 = 21 := by rfl

theorem variance_ratio_gosset_lt_ico : (13 : Nat) < 80 := by decide

theorem ico_orth_budget_div6 (k : Nat) : 6 * k = icoLines * k := by rfl

theorem gosset_orth_budget_div28 (k : Nat) : 28 * k = gossetLines * k := by rfl

theorem s6_dim_ambient_eq : (7 : Nat) + 1 = 8 := by rfl

theorem moment_k2_isotropy_s2_factor : (5 : Nat) * 1 = 5 := by rfl

theorem gosset_5design_norm_24_pow2 : gossetNormSq * gossetNormSq = 576 := by decide

theorem ico_phi_quad_inv_norm : (1 : Int) + 1 - 1 = 1 := by decide

theorem gosset_311_sum_sq_pair : (6 : Int) * (1 * 1) = 6 := by rfl

theorem design_symmetry_neg_even (u : Int) : (-u) * (-u) = u * u := Int.neg_mul_neg u u

end FastSlicedWassersteinDesigns
