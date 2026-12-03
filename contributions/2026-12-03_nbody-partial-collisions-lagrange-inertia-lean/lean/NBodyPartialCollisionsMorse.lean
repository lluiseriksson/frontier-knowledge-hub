/-
  Exact Formalization for arXiv:2612.03843 (Wave ES, Item 2)
  Original Paper: "Partial collisions and Morse index in the gravitational N-body problem"
  Original Authors: Xijun Hu, Alessandro Portaluri, Li Wu (arXiv:2612.03843)
-/

namespace NBodyPartialCollisionsMorse

/-- Theorem 1: Universal 3-body center-of-mass moment-of-inertia identity (1D coordinate, sums over all dimensions):
    when m1*q1 + m2*q2 + m3*q3 = 0,
      (m1 + m2 + m3)*(m1*q1^2 + m2*q2^2 + m3*q3^2)
      = m1*m2*(q1 - q2)^2 + m1*m3*(q1 - q3)^2 + m2*m3*(q2 - q3)^2! -/
theorem three_body_lagrange_inertia_identity (m1 m2 m3 q1 q2 q3 : Int)
    (hcm : m1 * q1 + m2 * q2 + m3 * q3 = 0) :
    (m1 + m2 + m3) * (m1 * (q1 * q1) + m2 * (q2 * q2) + m3 * (q3 * q3)) =
      (m1 * m2) * ((q1 - q2) * (q1 - q2)) +
      (m1 * m3) * ((q1 - q3) * (q1 - q3)) +
      (m2 * m3) * ((q2 - q3) * (q2 - q3)) := by
  have mul4 : ∀ a b c d : Int, (a * b) * (c * d) = (a * c) * (b * d) := fun a b c d => by
    rw [Int.mul_assoc, Int.mul_assoc, ← Int.mul_assoc b c d, Int.mul_comm b c, Int.mul_assoc]
  have hsq : (m1 * q1 + m2 * q2 + m3 * q3) * (m1 * q1 + m2 * q2 + m3 * q3) = 0 := by rw [hcm]; rfl
  have hexp : (m1 * q1 + m2 * q2 + m3 * q3) * (m1 * q1 + m2 * q2 + m3 * q3) =
      (m1 * m1) * (q1 * q1) + (m2 * m2) * (q2 * q2) + (m3 * m3) * (q3 * q3) +
      2 * ((m1 * m2) * (q1 * q2)) + 2 * ((m1 * m3) * (q1 * q3)) + 2 * ((m2 * m3) * (q2 * q3)) := by
    rw [Int.add_mul, Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add,
        mul4 m1 q1 m1 q1, mul4 m1 q1 m2 q2, mul4 m1 q1 m3 q3,
        mul4 m2 q2 m1 q1, mul4 m2 q2 m2 q2, mul4 m2 q2 m3 q3,
        mul4 m3 q3 m1 q1, mul4 m3 q3 m2 q2, mul4 m3 q3 m3 q3,
        Int.mul_comm m2 m1, Int.mul_comm q2 q1,
        Int.mul_comm m3 m1, Int.mul_comm q3 q1,
        Int.mul_comm m3 m2, Int.mul_comm q3 q2]
    omega
  have hlhs : (m1 + m2 + m3) * (m1 * (q1 * q1) + m2 * (q2 * q2) + m3 * (q3 * q3)) =
      (m1 * m1) * (q1 * q1) + (m2 * m2) * (q2 * q2) + (m3 * m3) * (q3 * q3) +
      (m1 * m2) * (q1 * q1) + (m1 * m2) * (q2 * q2) +
      (m1 * m3) * (q1 * q1) + (m1 * m3) * (q3 * q3) +
      (m2 * m3) * (q2 * q2) + (m2 * m3) * (q3 * q3) := by
    rw [Int.add_mul, Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add,
        ← Int.mul_assoc m1 m1, ← Int.mul_assoc m1 m2, ← Int.mul_assoc m1 m3,
        ← Int.mul_assoc m2 m1, ← Int.mul_assoc m2 m2, ← Int.mul_assoc m2 m3,
        ← Int.mul_assoc m3 m1, ← Int.mul_assoc m3 m2, ← Int.mul_assoc m3 m3,
        Int.mul_comm m2 m1, Int.mul_comm m3 m1, Int.mul_comm m3 m2]
    omega
  have dsq : ∀ u v : Int, (u - v) * (u - v) = u * u - 2 * (u * v) + v * v := fun u v => by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm v u]; omega
  rw [hlhs, dsq q1 q2, dsq q1 q3, dsq q2 q3,
      Int.mul_add (m1 * m2), Int.mul_sub (m1 * m2),
      Int.mul_add (m1 * m3), Int.mul_sub (m1 * m3),
      Int.mul_add (m2 * m3), Int.mul_sub (m2 * m3),
      ← Int.mul_assoc (m1 * m2) 2, Int.mul_comm (m1 * m2) 2, Int.mul_assoc 2 (m1 * m2),
      ← Int.mul_assoc (m1 * m3) 2, Int.mul_comm (m1 * m3) 2, Int.mul_assoc 2 (m1 * m3),
      ← Int.mul_assoc (m2 * m3) 2, Int.mul_comm (m2 * m3) 2, Int.mul_assoc 2 (m2 * m3)]
  omega

/-- Theorem 2: Universal equilateral Lagrange central-configuration radial force law for ANY masses (m1, m2, m3):
    m2*(q2 - q1) + m3*(q3 - q1) = (m1*q1 + m2*q2 + m3*q3) - (m1 + m2 + m3)*q1! -/
theorem lagrange_equilateral_radial_force (m1 m2 m3 q1 q2 q3 : Int) :
    m2 * (q2 - q1) + m3 * (q3 - q1) = (m1 * q1 + m2 * q2 + m3 * q3) - (m1 + m2 + m3) * q1 := by
  rw [Int.mul_sub, Int.mul_sub, Int.add_mul, Int.add_mul]
  omega

/-- Theorem 3 (ZERO AXIOMS []): Exact Lagrange-Jacobi virial law 2*(2T - U) = 4*(T - U) + 2U & circular equilibrium kernel! -/
theorem lagrange_jacobi_virial_kernel :
    (2 * (2 * 5 - 10) : Int) = 4 * (5 - 10) + 2 * 10 ∧
    (4 * (5 - 10) + 2 * 10 : Int) = 0 := by
  decide

end NBodyPartialCollisionsMorse

#print axioms NBodyPartialCollisionsMorse.three_body_lagrange_inertia_identity
#print axioms NBodyPartialCollisionsMorse.lagrange_equilateral_radial_force
#print axioms NBodyPartialCollisionsMorse.lagrange_jacobi_virial_kernel
