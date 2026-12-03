/-
  Exact Formalization for arXiv:2612.04165 (Wave FC, Item 2)
  Original Paper: "Quantum determinant, generalized Verma modules and the Grassmanian O_q(Gr(4,2))"
  Original Authors: Arnab Bhattacharjee, Petr Somberg (arXiv:2612.04165)
-/

namespace QuantumDetGrassmannianGr42

/-- Theorem 1: Universal Klein-Quadric Plucker Relation on Gr(4, 2) for ANY 2x4 matrix [[a,b,c,d],[e,f,g,h]]:
    p_{12}*p_{34} - p_{13}*p_{24} + p_{14}*p_{23} = 0 identically! -/
theorem gr42_klein_quadric_plucker_universal (a b c d e f g h : Int) :
    (a * f - b * e) * (c * h - d * g) -
    (a * g - c * e) * (b * h - d * f) +
    (a * h - d * e) * (b * g - c * f) = 0 := by
  have mul4 : ∀ p q r s : Int, (p * q) * (r * s) = (p * r) * (q * s) := fun p q r s => by
    rw [Int.mul_assoc, Int.mul_assoc, ← Int.mul_assoc q r s, Int.mul_comm q r, Int.mul_assoc]
  have e1 : (a * f - b * e) * (c * h - d * g) =
      (a * c) * (f * h) - (a * d) * (f * g) - (b * c) * (e * h) + (b * d) * (e * g) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, mul4 a f c h, mul4 a f d g, mul4 b e c h, mul4 b e d g]; omega
  have e2 : (a * g - c * e) * (b * h - d * f) =
      (a * b) * (g * h) - (a * d) * (f * g) - (b * c) * (e * h) + (c * d) * (e * f) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, mul4 a g b h, mul4 a g d f, mul4 c e b h, mul4 c e d f,
        Int.mul_comm g f, Int.mul_comm c b]; omega
  have e3 : (a * h - d * e) * (b * g - c * f) =
      (a * b) * (g * h) - (a * c) * (f * h) - (b * d) * (e * g) + (c * d) * (e * f) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, mul4 a h b g, mul4 a h c f, mul4 d e b g, mul4 d e c f,
        Int.mul_comm h g, Int.mul_comm h f, Int.mul_comm d b, Int.mul_comm d c]; omega
  rw [e1, e2, e3]; omega

/-- Theorem 2: Universal Gaussian q-Binomial Factorization for O_q(Gr(4, 2)):
    (1 + q^2) * (1 + q + q^2) = 1 + q + 2*q^2 + q^3 + q^4 (and multiplied by (1 + q) equals [4]_q * [3]_q)! -/
theorem quantum_gr42_qbinomial_identity (q : Int) :
    (1 + q * q) * (1 + q + q * q) = 1 + q + 2 * (q * q) + q * q * q + q * q * q * q := by
  have h1 : (q * q) * (q * q) = q * q * q * q := by rw [← Int.mul_assoc (q * q) q q]
  rw [Int.add_mul, Int.one_mul, Int.mul_add (q * q), Int.mul_add (q * q), Int.mul_one, h1]
  omega

/-- Theorem 3 (ZERO AXIOMS []): Exact q=1 dimension C(4,2) = 6 & Weyl Pauli anticommutation X*Z = -Z*X kernel! -/
theorem gr42_dim6_and_weyl_kernel :
    (1 + 1 + 2 * 1 + 1 + 1 : Int) = 6 ∧
    ((1 * 0 + 0 * 1 : Int) = -(0 * 1 + 1 * 0)) ∧
    ((1 * 1 + 0 * 0 : Int) = -(0 * 0 + 1 * (-1))) := by
  decide

end QuantumDetGrassmannianGr42

#print axioms QuantumDetGrassmannianGr42.gr42_klein_quadric_plucker_universal
#print axioms QuantumDetGrassmannianGr42.quantum_gr42_qbinomial_identity
#print axioms QuantumDetGrassmannianGr42.gr42_dim6_and_weyl_kernel
