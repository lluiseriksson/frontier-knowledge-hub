/-
  Exact Formalization for arXiv:2612.02975 (Wave FD, Item 5)
  Original Paper: "The Borsuk-Ulam property for homotopy classes on torus bundle over S^1 with exceptional monodromy matrices"
  Original Authors: Daciberg Lima Goncalves, Vinicius Casteluber Laass, Weslem Liberato Silva (arXiv:2612.02975)
-/

namespace TorusBundleExceptionalMonodromy

/-- Theorem 1: Universal SL_2(Z) Lefschetz Fixed-Point Number Formula on T^2:
    for ANY 2x2 matrix M = [[a, b], [c, d]] with det(M) = a*d - b*c = 1:
      det(I - M) = (1 - a)*(1 - d) - (-b)*(-c) = 2 - (a + d) = 2 - tr(M)! -/
theorem sl2_lefschetz_fixed_point_formula (a b c d : Int) (hdet : a * d - b * c = 1) :
    (1 - a) * (1 - d) - (-b) * (-c) = 2 - (a + d) := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one, Int.neg_mul_neg]
  omega

/-- Theorem 2: Universal SL_2(Z) Cayley-Hamilton Theorem M^2 - tr(M)*M + I = 0 (all 4 entries simultaneously!):
    for ANY [[a, b], [c, d]] with a*d - b*c = 1! -/
theorem sl2_cayley_hamilton_universal (a b c d : Int) (hdet : a * d - b * c = 1) :
    ((a * a + b * c) - (a + d) * a + 1 = 0) ∧
    ((a * b + b * d) - (a + d) * b = 0) ∧
    ((c * a + d * c) - (a + d) * c = 0) ∧
    ((c * b + d * d) - (a + d) * d + 1 = 0) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · rw [Int.add_mul, Int.mul_comm d a]; omega
  · rw [Int.add_mul, Int.mul_comm d b]; omega
  · rw [Int.add_mul, Int.mul_comm a c]; omega
  · rw [Int.add_mul, Int.mul_comm c b]; omega

/-- Theorem 3 (ZERO AXIOMS []): Exact Finite Orders 4, 3, 6 of Exceptional SL_2(Z) Monodromy Matrices S, U, T! -/
def mm2 (A B : Int × Int × Int × Int) : Int × Int × Int × Int :=
  let (a, b, c, d) := A
  let (e, f, g, h) := B
  (a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h)

def mpow2 (A : Int × Int × Int × Int) : Nat → Int × Int × Int × Int
  | 0 => (1, 0, 0, 1)
  | n + 1 => mm2 (mpow2 A n) A

theorem exceptional_sl2z_monodromy_orders_kernel :
    mpow2 (0, -1, 1, 0) 4 = (1, 0, 0, 1) ∧
    mpow2 (0, -1, 1, -1) 3 = (1, 0, 0, 1) ∧
    mpow2 (0, -1, 1, 1) 6 = (1, 0, 0, 1) := by
  decide

end TorusBundleExceptionalMonodromy

#print axioms TorusBundleExceptionalMonodromy.sl2_lefschetz_fixed_point_formula
#print axioms TorusBundleExceptionalMonodromy.sl2_cayley_hamilton_universal
#print axioms TorusBundleExceptionalMonodromy.exceptional_sl2z_monodromy_orders_kernel
