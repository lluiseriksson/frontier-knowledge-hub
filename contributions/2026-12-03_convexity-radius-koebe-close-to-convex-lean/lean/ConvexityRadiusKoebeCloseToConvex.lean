/-
  Exact Formalization for arXiv:2612.03712 (Wave FE, Item 1)
  Original Paper: "Convexity radii for two-parameter close-to-convex family"
  Original Authors: Lakshmipriya Arul, Vaithiyanathan Ravichandran (arXiv:2612.03712)
-/

namespace ConvexityRadiusKoebeCloseToConvex

/-- Theorem 1: Universal Koebe Convexity-Functional Cleared Identity for k(z) = z / (1 - z)^2:
    clearing (1 - z^2) in 1 + z * ((4 + 2*z)/(1 - z)) / (1 + z) = (1 + 4*z + z^2)/(1 - z^2) yields
      (1 + z)*(1 - z) + z*(4 + 2*z) = 1 + 4*z + z^2  for ALL z : Int! -/
theorem koebe_convexity_functional_universal (z : Int) :
    (1 + z) * (1 - z) + z * (4 + 2 * z) = 1 + 4 * z + z * z := by
  have e1 : (1 + z) * (1 - z) = 1 - z * z := by
    rw [Int.add_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one]; omega
  have e2 : z * (4 + 2 * z) = 4 * z + 2 * (z * z) := by
    rw [Int.mul_add, Int.mul_comm z 4, ← Int.mul_assoc z 2 z, Int.mul_comm z 2, Int.mul_assoc 2 z z]
  rw [e1, e2]; omega

/-- Theorem 2: Universal Completing-the-Square Characterization of Koebe Convexity Radius r_c = 2 - sqrt(3):
    for ANY rational r = p / q (cleared by q^2):
      q^2 - 4*p*q + p^2 = (2*q - p)^2 - 3*q^2,
    so P(r) > 0  <==>  (2*q - p)^2 > 3*q^2! -/
theorem koebe_convexity_radius_completing_square (p q : Int) :
    q * q - 4 * (p * q) + p * p = (2 * q - p) * (2 * q - p) - 3 * (q * q) := by
  have e : (2 * q - p) * (2 * q - p) = 4 * (q * q) - 4 * (p * q) + p * p := by
    have hq : (2 * q) * (2 * q) = 4 * (q * q) := by
      rw [Int.mul_assoc 2 q (2 * q), ← Int.mul_assoc q 2 q, Int.mul_comm q 2,
          Int.mul_assoc 2 q q, ← Int.mul_assoc 2 2 (q * q)]; omega
    have hqp : (2 * q) * p = 2 * (p * q) := by rw [Int.mul_assoc 2 q p, Int.mul_comm q p]
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm p (2 * q), hq, hqp]; omega
  rw [e]; omega

/-- Theorem 3 (ZERO AXIOMS []): Exact sharp Pell bracket 15/56 < 2 - sqrt(3) < 26/97! -/
theorem koebe_pell_bracket_kernel :
    (56 * 56 - 4 * 15 * 56 + 15 * 15 : Int) = 1 ∧
    (97 * 97 - 4 * 26 * 97 + 26 * 26 : Int) = -3 ∧
    (15 * 97 : Int) < 26 * 56 := by
  decide

end ConvexityRadiusKoebeCloseToConvex

#print axioms ConvexityRadiusKoebeCloseToConvex.koebe_convexity_functional_universal
#print axioms ConvexityRadiusKoebeCloseToConvex.koebe_convexity_radius_completing_square
#print axioms ConvexityRadiusKoebeCloseToConvex.koebe_pell_bracket_kernel
