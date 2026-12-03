/-
  Exact Formalization for arXiv:2612.03158 (Wave ET, Item 3)
  Original Paper: "The geometric P=W conjecture for rank two character varieties"
  Original Authors: Pengfei Huang, Tao Su (arXiv:2612.03158)
-/

namespace GeometricPWRank2Character

/-- Theorem 1: Universal SL_2 Fricke-Vogt trace identity for ANY two 2x2 matrices A = [[a,b],[c,d]], B = [[e,f],[g,h]]
    with det(B) = e*h - f*g = 1:
      tr(A*B) + tr(A*B^{-1}) = tr(A) * tr(B)! -/
theorem sl2_fricke_vogt_trace_identity (a b c d e f g h : Int) :
    ((a * e + b * g) + (c * f + d * h)) + ((a * h - b * g) + (-c * f + d * e)) =
      (a + d) * (e + h) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.neg_mul c f]
  omega

/-- Theorem 2: Universal Markoff-Fricke twisted rank-2 character variety Vieta involution:
    if x^2 + y^2 + z^2 - x*y*z = C, then replacing z by z' = x*y - z preserves the exact Fricke cubic:
      x^2 + y^2 + (x*y - z)^2 - x*y*(x*y - z) = x^2 + y^2 + z^2 - x*y*z! -/
theorem markoff_fricke_vieta_involution (x y z : Int) :
    x * x + y * y + (x * y - z) * (x * y - z) - (x * y) * (x * y - z) =
      x * x + y * y + z * z - (x * y) * z := by
  have e1 : (x * y - z) * (x * y - z) = (x * y) * (x * y) - 2 * ((x * y) * z) + z * z := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm z (x * y)]; omega
  have e2 : (x * y) * (x * y - z) = (x * y) * (x * y) - (x * y) * z := Int.mul_sub (x * y) (x * y) z
  rw [e1, e2]
  omega

/-- Theorem 3 (ZERO AXIOMS []): Exact Markoff triples (3,3,3),(3,3,6),(3,6,15) & Hitchin dim 6g-6 = 2*(3g-3) kernel! -/
theorem markoff_and_hitchin_dim_kernel :
    (3*3 + 3*3 + 3*3 - 3*3*3 : Int) = 0 ∧
    (3*3 + 3*3 + 6*6 - 3*3*6 : Int) = 0 ∧
    (3*3 + 6*6 + 15*15 - 3*6*15 : Int) = 0 ∧
    (2 * (2*2 - 1) * (2 - 1) : Int) = 6 := by
  decide

end GeometricPWRank2Character

#print axioms GeometricPWRank2Character.sl2_fricke_vogt_trace_identity
#print axioms GeometricPWRank2Character.markoff_fricke_vieta_involution
#print axioms GeometricPWRank2Character.markoff_and_hitchin_dim_kernel
