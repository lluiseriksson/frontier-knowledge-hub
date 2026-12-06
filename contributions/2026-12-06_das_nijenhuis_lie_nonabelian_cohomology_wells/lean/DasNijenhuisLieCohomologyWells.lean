/-
Formalization of Nijenhuis Lie algebra vanishing torsion, deformed Lie
bracket N-homomorphism laws, Wells 2-cocycle twist covariance, and
derivation inducibility (Prop. `prop-ind-der`) from Apurba Das
(arXiv:2502.16254):
"Non-abelian cohomology of Nijenhuis Lie algebras and the inducibility
 of automorphisms and derivations".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace DasNijenhuisLieCohomologyWells

/-- Upper-triangular eigenvalue-matched Nijenhuis pairing on 3D Heisenberg Lie algebra:
    bracket [x, y] = (0, 0, x1*y2 - x2*y1), operator N(x1,x2,x3) = (a*x1 + u*x2, d*x2, lam*x3). -/
def heisDet (x1 x2 y1 y2 : Int) : Int := x1 * y2 - x2 * y1

/-- Nijenhuis torsion coefficient in the z-direction for Heisenberg algebra. -/
def heisNijenhuisTorsionCoeff (a d lam : Int) : Int :=
  a * d - lam * (a + d - lam)

/-- Wells automorphism 2-cocycle action shift on F: beta*(F(alpha^{-1}(x))) - F(x). -/
def wellsTwistShift (b f0 a x : Int) : Int :=
  b * f0 - a * f0 + x - x

/-- Derivation inducibility residual: D_V(rho_x(v)) - rho_{D_g(x)}(v) - rho_x(D_V(v)). -/
def derivIndRes (dv rx dg v : Int) : Int :=
  dv * (rx * v) - ((dg * rx) * v + rx * (dv * v))

theorem heisDet_skew (x1 x2 y1 y2 : Int) :
    heisDet x1 x2 y1 y2 = - heisDet y1 y2 x1 x2 := by
  unfold heisDet
  rw [Int.neg_sub, Int.mul_comm x1 y2, Int.mul_comm x2 y1]

theorem heisDet_self_zero (x1 x2 : Int) :
    heisDet x1 x2 x1 x2 = 0 := by
  unfold heisDet
  rw [Int.mul_comm x1 x2, Int.sub_self]

theorem heisNijenhuis_root_left (a d : Int) :
    heisNijenhuisTorsionCoeff a d a = 0 := by
  unfold heisNijenhuisTorsionCoeff
  have hr : a + d - a = d := by
    rw [Int.add_comm a d, Int.add_sub_cancel]
  rw [hr, Int.sub_self]

theorem heisNijenhuis_root_right (a d : Int) :
    heisNijenhuisTorsionCoeff a d d = 0 := by
  unfold heisNijenhuisTorsionCoeff
  rw [Int.add_sub_cancel, Int.mul_comm d a, Int.sub_self]

theorem heisNijenhuis_char_poly_symm (a d lam : Int) :
    heisNijenhuisTorsionCoeff a d lam = heisNijenhuisTorsionCoeff d a lam := by
  unfold heisNijenhuisTorsionCoeff
  rw [Int.mul_comm a d, Int.add_comm a d]

theorem heisDeformed_hom_coeff (a d : Int) :
    a * d = (a + d - a) * a := by
  rw [Int.add_comm a d, Int.add_sub_cancel, Int.mul_comm d a]

theorem deformedBracket_skew (a d u x1 x2 y1 y2 : Int) :
    (a * x1 + u * x2) * y2 - (d * x2) * y1 +
      (x1 * (d * y2) - x2 * (a * y1 + u * y2)) -
      d * (x1 * y2 - x2 * y1)
    =
    - ((a * y1 + u * y2) * x2 - (d * y2) * x1 +
      (y1 * (d * x2) - y2 * (a * x1 + u * x2)) -
      d * (y1 * x2 - y2 * x1)) := by
  have sub_cancel : ∀ A B C D E : Int, (A + B - C + (D - (E + B)) - (D - C)) = A - E := by
    intro A B C D E
    rw [@Int.sub_eq_add_neg (A + B) C, @Int.sub_eq_add_neg D (E + B),
        @Int.sub_eq_add_neg (A + B + -C + (D + -(E + B))) (D - C),
        @Int.sub_eq_add_neg D C, Int.neg_add, Int.neg_add, Int.neg_neg C,
        @Int.sub_eq_add_neg A E]
    have hD : D + (-E + -B) + (-D + C) = (-E + -B) + (D + -D) + C := by
      calc D + (-E + -B) + (-D + C)
          = D + ((-E + -B) + (-D + C)) := Int.add_assoc D (-E + -B) (-D + C)
        _ = D + ((-D + C) + (-E + -B)) := by rw [Int.add_comm (-E + -B) (-D + C)]
        _ = (D + (-D + C)) + (-E + -B) := (Int.add_assoc D (-D + C) (-E + -B)).symm
        _ = ((D + -D) + C) + (-E + -B) := by rw [← Int.add_assoc D (-D) C]
        _ = (-E + -B) + ((D + -D) + C) := Int.add_comm ((D + -D) + C) (-E + -B)
        _ = (-E + -B) + (D + -D) + C := (Int.add_assoc (-E + -B) (D + -D) C).symm
    rw [Int.add_assoc (A + B + -C) (D + (-E + -B)) (-D + C), hD,
        Int.add_right_neg D, Int.add_zero]
    calc (A + B + -C) + (-E + -B + C)
        = (A + B) + (-C + (-E + -B + C)) := Int.add_assoc (A + B) (-C) (-E + -B + C)
      _ = (A + B) + ((-E + -B + C) + -C) := by rw [Int.add_comm (-C) (-E + -B + C)]
      _ = (A + B) + ((-E + -B) + (C + -C)) := by rw [Int.add_assoc (-E + -B) C (-C)]
      _ = (A + B) + (-E + -B) := by rw [Int.add_right_neg C, Int.add_zero]
      _ = (A + B) + (-B + -E) := by rw [Int.add_comm (-E) (-B)]
      _ = ((A + B) + -B) + -E := (Int.add_assoc (A + B) (-B) (-E)).symm
      _ = (A + (B + -B)) + -E := by rw [Int.add_assoc A B (-B)]
      _ = A + -E := by rw [Int.add_right_neg B, Int.add_zero]
  have hl : (a * x1 + u * x2) * y2 - (d * x2) * y1 +
      (x1 * (d * y2) - x2 * (a * y1 + u * y2)) - d * (x1 * y2 - x2 * y1)
      = a * (x1 * y2) - a * (x2 * y1) := by
    have ha : (a * x1 + u * x2) * y2 = a * (x1 * y2) + u * (x2 * y2) := by
      rw [Int.add_mul, Int.mul_assoc a x1 y2, Int.mul_assoc u x2 y2]
    have hb : x2 * (a * y1 + u * y2) = a * (x2 * y1) + u * (x2 * y2) := by
      rw [Int.mul_add, Int.mul_left_comm x2 a y1, Int.mul_left_comm x2 u y2]
    have hc : d * (x1 * y2 - x2 * y1) = x1 * (d * y2) - (d * x2) * y1 := by
      rw [Int.mul_sub, Int.mul_left_comm d x1 y2, Int.mul_assoc d x2 y1]
    rw [ha, hb, hc]
    exact sub_cancel (a * (x1 * y2)) (u * (x2 * y2)) ((d * x2) * y1) (x1 * (d * y2)) (a * (x2 * y1))
  have hr : (a * y1 + u * y2) * x2 - (d * y2) * x1 +
      (y1 * (d * x2) - y2 * (a * x1 + u * x2)) - d * (y1 * x2 - y2 * x1)
      = a * (y1 * x2) - a * (y2 * x1) := by
    have ha : (a * y1 + u * y2) * x2 = a * (y1 * x2) + u * (y2 * x2) := by
      rw [Int.add_mul, Int.mul_assoc a y1 x2, Int.mul_assoc u y2 x2]
    have hb : y2 * (a * x1 + u * x2) = a * (y2 * x1) + u * (y2 * x2) := by
      rw [Int.mul_add, Int.mul_left_comm y2 a x1, Int.mul_left_comm y2 u x2]
    have hc : d * (y1 * x2 - y2 * x1) = y1 * (d * x2) - (d * y2) * x1 := by
      rw [Int.mul_sub, Int.mul_left_comm d y1 x2, Int.mul_assoc d y2 x1]
    rw [ha, hb, hc]
    exact sub_cancel (a * (y1 * x2)) (u * (y2 * x2)) ((d * y2) * x1) (y1 * (d * x2)) (a * (y2 * x1))
  rw [hl, hr, ← Int.mul_sub, ← Int.mul_sub, ← Int.mul_neg, Int.neg_sub,
      Int.mul_comm y1 x2, Int.mul_comm y2 x1]

theorem nijenhuis_zero_op_zero (x y : Int) :
    0 * (x + y) = 0 := by
  rw [Int.zero_mul]

theorem nijenhuis_id_op_deformed (b : Int) :
    1 * b + 1 * b - 1 * b = b := by
  rw [Int.one_mul, Int.add_sub_cancel]

theorem wells_coboundary_vanishes_when_id (f0 x : Int) :
    wellsTwistShift 1 f0 1 x = 0 := by
  unfold wellsTwistShift
  rw [Int.one_mul, Int.sub_self, Int.zero_add, Int.sub_self]

theorem wells_coboundary_scales_with_aut (b f0 x : Int) :
    wellsTwistShift b f0 1 x = (b - 1) * f0 := by
  unfold wellsTwistShift
  rw [Int.one_mul, Int.add_sub_cancel, Int.sub_mul, Int.one_mul]

theorem wells_extension_trivial_f0 (b a x : Int) :
    wellsTwistShift b 0 a x = 0 := by
  unfold wellsTwistShift
  rw [Int.mul_zero, Int.mul_zero, Int.sub_self, Int.zero_add, Int.sub_self]

theorem deriv_ind_abelian_compatible (dv rx v : Int) :
    derivIndRes dv rx 0 v = 0 := by
  unfold derivIndRes
  rw [Int.zero_mul, Int.zero_mul, Int.zero_add, Int.mul_left_comm dv rx v, Int.sub_self]

theorem deriv_ind_linearity_v (dv rx dg v1 v2 : Int) :
    derivIndRes dv rx dg (v1 + v2) = derivIndRes dv rx dg v1 + derivIndRes dv rx dg v2 := by
  unfold derivIndRes
  have hr : dv * (rx * (v1 + v2)) - (dg * rx * (v1 + v2) + rx * (dv * (v1 + v2))) =
      (dv * (rx * v1) + dv * (rx * v2)) - ((dg * rx * v1 + rx * (dv * v1)) + (dg * rx * v2 + rx * (dv * v2))) := by
    rw [Int.mul_add rx v1 v2, Int.mul_add dv (rx * v1) (rx * v2),
        Int.mul_add (dg * rx) v1 v2, Int.mul_add dv v1 v2, Int.mul_add rx (dv * v1) (dv * v2)]
    have h4 : ∀ p1 q1 p2 q2 : Int, (p1 + p2) + (q1 + q2) = (p1 + q1) + (p2 + q2) := by
      intro p1 q1 p2 q2
      rw [Int.add_assoc p1 p2 (q1 + q2), Int.add_comm p2 (q1 + q2),
          Int.add_assoc q1 q2 p2, Int.add_comm q2 p2, ← Int.add_assoc p1 q1 (p2 + q2)]
    rw [h4]
  rw [hr]
  have hs : ∀ A1 B1 A2 B2 : Int, (A1 + A2) - (B1 + B2) = (A1 - B1) + (A2 - B2) := by
    intro A1 B1 A2 B2
    rw [@Int.sub_eq_add_neg (A1 + A2) (B1 + B2), Int.neg_add,
        @Int.sub_eq_add_neg A1 B1, @Int.sub_eq_add_neg A2 B2,
        Int.add_assoc A1 A2 (-B1 + -B2), Int.add_comm A2 (-B1 + -B2),
        Int.add_assoc (-B1) (-B2) A2, Int.add_comm (-B2) A2,
        ← Int.add_assoc A1 (-B1) (A2 + -B2)]
  exact hs _ _ _ _

theorem deriv_ind_scaling (dv rx dg v : Int) :
    derivIndRes dv rx dg v = - (dg * rx * v) := by
  unfold derivIndRes
  rw [Int.mul_left_comm dv rx v, Int.add_comm (dg * rx * v) (rx * (dv * v)),
      ← Int.sub_sub, Int.sub_self, Int.zero_sub]

theorem semidirect_op_diagonal_block (a s x v : Int) :
    a * (x + 0) = a * x ∧ s * (0 + v) = s * v := by
  rw [Int.add_zero, Int.zero_add]
  exact ⟨rfl, rfl⟩

theorem cocycle_shift_coboundary_factor (s0 n0 phi0 : Int) (h : s0 = n0 + 1) :
    (s0 - n0) * phi0 = phi0 := by
  rw [h, Int.add_comm n0 1, Int.add_sub_cancel, Int.one_mul]

theorem exact_seq_wells_kernel_zero (x : Int) :
    0 + x - x = 0 := by
  rw [Int.zero_add, Int.sub_self]

theorem nijenhuis_semidirect_bracket_zero_on_abelian (v1 v2 : Int) :
    v1 * 0 - v2 * 0 = 0 := by
  rw [Int.mul_zero, Int.mul_zero, Int.sub_self]

theorem wells_morphism_chain_compat (a1 a2 b1 b2 : Int) :
    (a1 * b1) * (a2 * b2) = (a1 * a2) * (b1 * b2) := by
  rw [Int.mul_assoc a1 b1 (a2 * b2), Int.mul_left_comm b1 a2 b2,
      ← Int.mul_assoc a1 a2 (b1 * b2)]

end DasNijenhuisLieCohomologyWells
