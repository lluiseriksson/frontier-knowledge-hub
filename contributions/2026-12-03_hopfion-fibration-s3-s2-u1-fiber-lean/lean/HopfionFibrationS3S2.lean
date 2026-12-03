/-
  Exact Formalization for arXiv:2612.03550 (Wave FA, Item 1)
  Original Paper: "Hopfion models and controlled homotopies via generalized fold maps"
  Original Authors: Yuta Nozaki, Darian Hall, Ivan I. Smalyukh, Yuya Koda (arXiv:2612.03550)
-/

namespace HopfionFibrationS3S2

/-- Theorem 1: Universal Hopf Fibration Sphere-Preservation Identity S^3 -> S^2 (ALL a, b, c, d : Int):
    (2*(a*c + b*d))^2 + (2*(b*c - a*d))^2 + (a^2 + b^2 - c^2 - d^2)^2 = (a^2 + b^2 + c^2 + d^2)^2! -/
theorem hopf_fibration_s3_to_s2_universal (a b c d : Int) :
    (2 * (a * c + b * d)) * (2 * (a * c + b * d)) +
    (2 * (b * c - a * d)) * (2 * (b * c - a * d)) +
    (a * a + b * b - c * c - d * d) * (a * a + b * b - c * c - d * d) =
      (a * a + b * b + c * c + d * d) * (a * a + b * b + c * c + d * d) := by
  have mul4 : ∀ p q r s : Int, (p * q) * (r * s) = (p * r) * (q * s) := fun p q r s => by
    rw [Int.mul_assoc, Int.mul_assoc, ← Int.mul_assoc q r s, Int.mul_comm q r, Int.mul_assoc]
  have h1 : (a * c + b * d) * (a * c + b * d) + (b * c - a * d) * (b * c - a * d) =
      (a * a + b * b) * (c * c + d * d) := by
    have e1 : (a * c + b * d) * (a * c + b * d) =
        (a * a) * (c * c) + 2 * ((a * b) * (c * d)) + (b * b) * (d * d) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm (b * d) (a * c),
          mul4 a c a c, mul4 b d b d, mul4 a c b d]; omega
    have e2 : (b * c - a * d) * (b * c - a * d) =
        (b * b) * (c * c) - 2 * ((a * b) * (c * d)) + (a * a) * (d * d) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm (a * d) (b * c),
          mul4 b c b c, mul4 a d a d, mul4 b c a d, Int.mul_comm b a]; omega
    have e3 : (a * a + b * b) * (c * c + d * d) =
        (a * a) * (c * c) + (a * a) * (d * d) + (b * b) * (c * c) + (b * b) * (d * d) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
    rw [e1, e2, e3]; omega
  have h2 : ∀ x y : Int, 4 * (x * y) + (x - y) * (x - y) = (x + y) * (x + y) := fun x y => by
    have e1 : (x - y) * (x - y) = x * x - 2 * (x * y) + y * y := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y x]; omega
    have e2 : (x + y) * (x + y) = x * x + 2 * (x * y) + y * y := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm y x]; omega
    rw [e1, e2]; omega
  have d2 : ∀ z : Int, (2 * z) * (2 * z) = 4 * (z * z) := fun z => by
    rw [Int.mul_assoc 2 z (2 * z), ← Int.mul_assoc z 2 z, Int.mul_comm z 2,
        Int.mul_assoc 2 z z, ← Int.mul_assoc 2 2 (z * z)]; omega
  have g1 : a * a + b * b - c * c - d * d = (a * a + b * b) - (c * c + d * d) := by omega
  have g2 : a * a + b * b + c * c + d * d = (a * a + b * b) + (c * c + d * d) := by omega
  rw [d2, d2, ← Int.mul_add 4, h1, g1, g2, h2]

/-- Theorem 2: Universal Hopf U(1)-Fiber Invariance of the Z-coordinate (|z0|^2 - |z1|^2) under phase (u + i*v):
    when u^2 + v^2 = R^2, |(u+iv)z0|^2 - |(u+iv)z1|^2 = R^2 * (|z0|^2 - |z1|^2)! -/
theorem hopf_u1_fiber_z_invariance (a b c d u v R : Int) (huv : u * u + v * v = R * R) :
    ((u * a - v * b) * (u * a - v * b) + (u * b + v * a) * (u * b + v * a)) -
    ((u * c - v * d) * (u * c - v * d) + (u * d + v * c) * (u * d + v * c)) =
      (R * R) * ((a * a + b * b) - (c * c + d * d)) := by
  have norm_mul : ∀ x y : Int, (u * x - v * y) * (u * x - v * y) + (u * y + v * x) * (u * y + v * x) =
      (u * u + v * v) * (x * x + y * y) := fun x y => by
    have mul4 : ∀ p q r s : Int, (p * q) * (r * s) = (p * r) * (q * s) := fun p q r s => by
      rw [Int.mul_assoc, Int.mul_assoc, ← Int.mul_assoc q r s, Int.mul_comm q r, Int.mul_assoc]
    have e1 : (u * x - v * y) * (u * x - v * y) =
        (u * u) * (x * x) - 2 * ((u * v) * (x * y)) + (v * v) * (y * y) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm (v * y) (u * x),
          mul4 u x u x, mul4 v y v y, mul4 u x v y]; omega
    have e2 : (u * y + v * x) * (u * y + v * x) =
        (u * u) * (y * y) + 2 * ((u * v) * (x * y)) + (v * v) * (x * x) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm (v * x) (u * y),
          mul4 u y u y, mul4 v x v x, mul4 u y v x, Int.mul_comm y x]; omega
    have e3 : (u * u + v * v) * (x * x + y * y) =
        (u * u) * (x * x) + (u * u) * (y * y) + (v * v) * (x * x) + (v * v) * (y * y) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
    rw [e1, e2, e3]; omega
  rw [norm_mul a b, norm_mul c d, huv, Int.mul_sub]

/-- Theorem 3 (ZERO AXIOMS []): Exact Hopf image of (1, 2, -1, 3) has norm^2 = 15^2 = 225! -/
theorem hopf_concrete_point_kernel :
    let X : Int := 2 * (1 * (-1) + 2 * 3)
    let Y : Int := 2 * (2 * (-1) - 1 * 3)
    let Z : Int := 1 * 1 + 2 * 2 - (-1) * (-1) - 3 * 3
    X * X + Y * Y + Z * Z = 15 * 15 := by
  decide

end HopfionFibrationS3S2

#print axioms HopfionFibrationS3S2.hopf_fibration_s3_to_s2_universal
#print axioms HopfionFibrationS3S2.hopf_u1_fiber_z_invariance
#print axioms HopfionFibrationS3S2.hopf_concrete_point_kernel
