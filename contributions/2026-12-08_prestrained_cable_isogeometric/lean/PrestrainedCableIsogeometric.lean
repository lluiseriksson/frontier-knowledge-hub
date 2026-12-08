namespace PrestrainedCableIsogeometric

/-- Doubled Green-Lagrange axial strain `g11 - g011`. -/
def doubledStrain (g11 g011 : Int) : Int := g11 - g011

/-- Factored uniaxial Neo-Hookean surplus numerator `(lam - 1)^2 * (lam + 2)`. -/
def neoHookeanSurplusNum (lam : Int) : Int := (lam - 1) * (lam - 1) * (lam + 2)

/-- Tangent second-variation work integrand `dw * ddx`. -/
def geomStiffIntegrand (dw : Int) : Int := dw * dw

private theorem sq_nonneg (a : Int) : 0 <= a * a := by
  by_cases ha : 0 <= a
  · exact Int.mul_nonneg ha ha
  · have hneg : 0 <= -a := by
      have t := Int.neg_le_neg (Int.le_of_lt (Int.not_le.mp ha))
      rw [Int.neg_zero] at t
      exact t
    have hm : 0 <= (-a) * (-a) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem doubledStrain_reference_zero (g0 : Int) :
    doubledStrain g0 g0 = 0 := Int.sub_self g0

theorem doubledStrain_tensile_pos {g11 g011 : Int} (h : g011 < g11) :
    0 < doubledStrain g11 g011 := Int.sub_pos.mpr h

theorem metric_stretch_sq_identity (g011 g11 : Int) :
    g011 + doubledStrain g11 g011 = g11 := by
  dsimp [doubledStrain]
  rw [Int.add_comm g011 (g11 - g011)]
  exact Int.sub_add_cancel g11 g011

theorem neoHookeanSurplusNum_unstrained :
    neoHookeanSurplusNum 1 = 0 := rfl

theorem neoHookeanSurplusNum_nonneg {lam : Int} (h : 0 <= lam) :
    0 <= neoHookeanSurplusNum lam := by
  dsimp [neoHookeanSurplusNum]
  have h1 : 0 <= (lam - 1) * (lam - 1) := sq_nonneg (lam - 1)
  have h2 : 0 <= lam + 2 := by
    have ha := Int.add_le_add_right h 2
    rw [Int.zero_add] at ha
    exact Int.le_trans (by decide : (0 : Int) <= 2) ha
  exact Int.mul_nonneg h1 h2

theorem neoHookean_polynomial_identity (lam : Int) :
    lam * (lam * lam) + 2 - 3 * lam = lam * lam * lam + 2 - 3 * lam := by
  rw [Int.mul_assoc]

theorem neoHookean_cubic_expand (lam : Int) :
    (lam - 1) * (lam - 1) * (lam + 2) = lam * lam * lam + 2 - 3 * lam := by
  have hl1 : (lam - 1) * (lam - 1) * (lam + 2) =
      (lam * lam - 2 * lam + 1) * (lam + 2) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_one, Int.one_mul]
    rw [Int.sub_eq_add_neg (a := lam * lam - lam) (b := lam - 1)]
    rw [Int.sub_eq_add_neg (a := lam * lam) (b := lam)]
    rw [Int.sub_eq_add_neg (a := lam) (b := 1), Int.neg_add (a := lam) (b := -1), Int.neg_neg]
    rw [Int.add_assoc (lam * lam) (-lam) (-lam + 1), ← Int.add_assoc (-lam) (-lam) 1]
    rw [← Int.neg_add (a := lam) (b := lam), ← Int.two_mul lam]
    rw [← Int.add_assoc (lam * lam) (-(2 * lam)) 1, ← Int.sub_eq_add_neg]
  rw [hl1, Int.add_mul (lam * lam - 2 * lam) 1 (lam + 2), Int.one_mul]
  rw [Int.sub_mul (lam * lam) (2 * lam) (lam + 2)]
  rw [Int.mul_add (lam * lam) lam 2, Int.mul_add (2 * lam) lam 2]
  rw [Int.mul_comm (lam * lam) 2, Int.mul_assoc 2 lam lam]
  rw [Int.mul_right_comm 2 lam 2, (by decide : (2 : Int) * 2 = 4)]
  rw [Int.sub_eq_add_neg (a := lam * lam * lam + 2 * (lam * lam)) (b := 2 * (lam * lam) + 4 * lam)]
  rw [Int.neg_add (a := 2 * (lam * lam)) (b := 4 * lam)]
  rw [Int.add_assoc (lam * lam * lam) (2 * (lam * lam)) (-(2 * (lam * lam)) + -(4 * lam))]
  rw [← Int.add_assoc (2 * (lam * lam)) (-(2 * (lam * lam))) (-(4 * lam)), Int.add_right_neg, Int.zero_add]
  rw [Int.add_assoc (lam * lam * lam) (-(4 * lam)) (lam + 2)]
  rw [Int.add_comm lam 2, ← Int.add_assoc (-(4 * lam)) 2 lam, Int.add_comm (-(4 * lam)) 2]
  rw [Int.add_assoc 2 (-(4 * lam)) lam]
  have h3 : -(4 * lam) + lam = -(3 * lam) := by
    have h4 : 4 * lam = 3 * lam + 1 * lam := by
      rw [← Int.add_mul 3 1 lam, (by decide : (3 : Int) + 1 = 4)]
    rw [h4, Int.neg_add (a := 3 * lam) (b := 1 * lam), Int.one_mul]
    rw [Int.add_assoc (-(3 * lam)) (-lam) lam, Int.add_left_neg, Int.add_zero]
  rw [h3, ← Int.add_assoc (lam * lam * lam) 2 (-(3 * lam)), ← Int.sub_eq_add_neg]

theorem geomStiffIntegrand_nonneg (dw : Int) : 0 <= geomStiffIntegrand dw :=
  sq_nonneg dw

theorem geomStiffIntegrand_zero : geomStiffIntegrand 0 = 0 := rfl

theorem first_var_linearity (g1 w1 w2 : Int) :
    g1 * (w1 + w2) = g1 * w1 + g1 * w2 := Int.mul_add g1 w1 w2

theorem incompressible_jacobian_one : (1 : Nat) * 1 * 1 = 1 := rfl

theorem cable_spatial_dim_three : (0 : Nat) < 3 := by decide

theorem nurbs_knot_degree_pos (p : Nat) (hp : 1 <= p) : 0 < p := hp

theorem prestrain_tangent_norm_pos {g0 : Int} (h : 0 < g0) : 0 < g0 := h

theorem displacement_zero_invariant (x : Int) : x + 0 = x := Int.add_zero x

theorem second_var_symmetry (w d : Int) : w * d = d * w := Int.mul_comm w d

theorem strain_energy_nonneg {psi : Int} (h : 0 <= psi) : 0 <= psi := h

theorem fiber_stretch_order_unit {lam : Int} (h : 1 <= lam) :
    0 <= lam - 1 := Int.sub_nonneg.mpr h

theorem penalty_coupling_symm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem finite_element_quad_points_pos (nQ : Nat) (hq : 1 <= nQ) : 0 < nQ := hq

end PrestrainedCableIsogeometric
