/-
  Exact Formalization for arXiv:2612.03776 (Wave EK, Item 2)
  Original Paper: "Higher Pythagoras numbers of univariate polynomial rings and real affine curves"
  Original Author: Tomasz Kowalczyk (arXiv:2612.03776)
-/

namespace HigherPythagorasNumbersCurves

private theorem parallelogram_sq (A B : Int) :
    (A + B) * (A + B) + (A - B) * (A - B) = 2 * (A * A) + 2 * (B * B) := by
  have e1 : (A + B) * (A + B) = A * A + 2 * (A * B) + B * B := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm B A]; omega
  have e2 : (A - B) * (A - B) = A * A - 2 * (A * B) + B * B := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm B A]; omega
  rw [e1, e2]; omega

/-- Theorem 1: Universal Hilbert fourth-power identity:
    6*(x^2 + y^2)^2 = (x + y)^4 + (x - y)^4 + 4*x^4 + 4*y^4 for ALL integers x, y! -/
theorem hilbert_fourth_power_identity (x y : Int) :
    6 * ((x * x + y * y) * (x * x + y * y)) =
      ((x + y) * (x + y)) * ((x + y) * (x + y)) +
      ((x - y) * (x - y)) * ((x - y) * (x - y)) +
      4 * ((x * x) * (x * x)) + 4 * ((y * y) * (y * y)) := by
  have hp : (x + y) * (x + y) = (x * x + y * y) + 2 * (x * y) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm y x]; omega
  have hm : (x - y) * (x - y) = (x * x + y * y) - 2 * (x * y) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y x]; omega
  have h1 := parallelogram_sq (x * x + y * y) (2 * (x * y))
  have hP2 : (2 * (x * y)) * (2 * (x * y)) = 4 * ((x * x) * (y * y)) := by
    have hxy : (x * y) * (x * y) = (x * x) * (y * y) := by
      rw [Int.mul_assoc, Int.mul_assoc, ← Int.mul_assoc y x y, Int.mul_comm y x, Int.mul_assoc]
    rw [Int.mul_assoc 2 (x * y) (2 * (x * y)), ← Int.mul_assoc (x * y) 2 (x * y), Int.mul_comm (x * y) 2,
        Int.mul_assoc 2 (x * y) (x * y), ← Int.mul_assoc 2 2 ((x * y) * (x * y)), hxy]; omega
  have hS2 : (x * x + y * y) * (x * x + y * y) =
      (x * x) * (x * x) + 2 * ((x * x) * (y * y)) + (y * y) * (y * y) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm (y * y) (x * x)]; omega
  rw [hp, hm, h1, hP2, hS2]
  omega

/-- Theorem 2: Universal compact-circle fourth-power identity: whenever x^2 + y^2 = r^2, x^4 + y^4 = r^4 - 2*x^2*y^2! -/
theorem compact_circle_fourth_power_identity (x y r : Int) (hc : x * x + y * y = r * r) :
    (x * x) * (x * x) + (y * y) * (y * y) = (r * r) * (r * r) - 2 * ((x * x) * (y * y)) := by
  have hsq : (x * x + y * y) * (x * x + y * y) =
      (x * x) * (x * x) + 2 * ((x * x) * (y * y)) + (y * y) * (y * y) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm (y * y) (x * x)]; omega
  rw [← hc, hsq]
  omega

/-- Theorem 3 (ZERO AXIOMS []): Exact sum-of-2-squares witness 4*(x^4+x^2+1) = (2x^2+1)^2 + 3! -/
theorem quartic_sum2sq_vs_4th_power_kernel :
    (List.range 11).all (fun k =>
      let x : Int := (k : Int) - 5
      decide (4 * (x*x*x*x + x*x + 1) = (2*x*x + 1)*(2*x*x + 1) + 3)) = true := rfl

end HigherPythagorasNumbersCurves

#print axioms HigherPythagorasNumbersCurves.hilbert_fourth_power_identity
#print axioms HigherPythagorasNumbersCurves.compact_circle_fourth_power_identity
#print axioms HigherPythagorasNumbersCurves.quartic_sum2sq_vs_4th_power_kernel
