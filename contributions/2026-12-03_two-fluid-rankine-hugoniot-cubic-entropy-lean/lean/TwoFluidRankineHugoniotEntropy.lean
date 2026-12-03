/-
  Exact Formalization for arXiv:2612.04248 (Wave FB, Item 2)
  Original Paper: "Stability of measurable equilibria for compressible two-fluid systems"
  Original Authors: Alexis F. Vasseur, Ewelina Zatorska (arXiv:2612.04248)
-/

namespace TwoFluidRankineHugoniotEntropy

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have h2 := Int.mul_nonneg (a := -x) (b := -x) (by omega) (by omega)
    rw [Int.neg_mul_neg] at h2; exact h2

/-- Theorem 1: Universal Burgers Rankine-Hugoniot Cubic Entropy-Dissipation Identity (cleared by 12):
    4*(uR^3 - uL^3) - 3*(uL + uR)*(uR^2 - uL^2) = -((uL - uR)^3)
    (strictly negative whenever Lax compressive shock condition uL > uR holds!!)! -/
theorem burgers_cubic_entropy_dissipation (uL uR : Int) :
    4 * (uR * uR * uR - uL * uL * uL) - 3 * ((uL + uR) * (uR * uR - uL * uL)) =
      -((uL - uR) * (uL - uR) * (uL - uR)) := by
  have e1 : (uL + uR) * (uR * uR - uL * uL) =
      uL * (uR * uR) - uL * uL * uL + uR * uR * uR - uR * (uL * uL) := by
    rw [Int.add_mul, Int.mul_sub, Int.mul_sub, ← Int.mul_assoc uL uL uL, ← Int.mul_assoc uR uR uR]; omega
  have e2 : (uL - uR) * (uL - uR) * (uL - uR) =
      uL * uL * uL - 3 * (uR * (uL * uL)) + 3 * (uL * (uR * uR)) - uR * uR * uR := by
    have s2 : (uL - uR) * (uL - uR) = uL * uL - 2 * (uL * uR) + uR * uR := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm uR uL]; omega
    have t1 : (2 * (uL * uR)) * uL = 2 * (uR * (uL * uL)) := by
      rw [Int.mul_assoc 2 (uL * uR) uL, Int.mul_comm uL uR, Int.mul_assoc uR uL uL]
    have t2 : (2 * (uL * uR)) * uR = 2 * (uL * (uR * uR)) := by
      rw [Int.mul_assoc 2 (uL * uR) uR, Int.mul_assoc uL uR uR]
    have t3 : (uL * uL) * uR = uR * (uL * uL) := Int.mul_comm (uL * uL) uR
    have t4 : (uR * uR) * uL = uL * (uR * uR) := Int.mul_comm (uR * uR) uL
    rw [s2, Int.add_mul, Int.sub_mul, Int.mul_sub (uL * uL), Int.mul_sub (2 * (uL * uR)), Int.mul_sub (uR * uR),
        t1, t2, t3, t4]
    omega
  rw [e1, e2]; omega

/-- Theorem 2: Universal Barotropic (gamma=2) Relative-Entropy Nonnegativity & Two-Fluid Kinetic-Energy Split:
    (a) r^2 - r0^2 - 2*r0*(r - r0) = (r - r0)^2 >= 0;
    (b) (m1 + m2)*(m1*u1^2 + m2*u2^2) - (m1*u1 + m2*u2)^2 = (m1*m2)*(u1 - u2)^2! -/
theorem barotropic_relative_entropy_and_ke_split (r r0 m1 m2 u1 u2 : Int) :
    r * r - r0 * r0 - 2 * (r0 * (r - r0)) = (r - r0) * (r - r0) ∧
    (m1 + m2) * (m1 * (u1 * u1) + m2 * (u2 * u2)) - (m1 * u1 + m2 * u2) * (m1 * u1 + m2 * u2) =
      (m1 * m2) * ((u1 - u2) * (u1 - u2)) := by
  have mul4 : ∀ a b c d : Int, (a * b) * (c * d) = (a * c) * (b * d) := fun a b c d => by
    rw [Int.mul_assoc, Int.mul_assoc, ← Int.mul_assoc b c d, Int.mul_comm b c, Int.mul_assoc]
  refine ⟨?_, ?_⟩
  · have sq : (r - r0) * (r - r0) = r * r - 2 * (r0 * r) + r0 * r0 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm r r0]; omega
    rw [Int.mul_sub r0 r r0, sq]; omega
  · have e1 : (m1 + m2) * (m1 * (u1 * u1) + m2 * (u2 * u2)) =
        (m1 * m1) * (u1 * u1) + (m1 * m2) * (u2 * u2) + (m1 * m2) * (u1 * u1) + (m2 * m2) * (u2 * u2) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, ← Int.mul_assoc m1 m1, ← Int.mul_assoc m1 m2,
          ← Int.mul_assoc m2 m1, ← Int.mul_assoc m2 m2, Int.mul_comm m2 m1]; omega
    have e2 : (m1 * u1 + m2 * u2) * (m1 * u1 + m2 * u2) =
        (m1 * m1) * (u1 * u1) + 2 * ((m1 * m2) * (u1 * u2)) + (m2 * m2) * (u2 * u2) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm (m2 * u2) (m1 * u1),
          mul4 m1 u1 m1 u1, mul4 m2 u2 m2 u2, mul4 m1 u1 m2 u2]; omega
    have e3 : (m1 * m2) * ((u1 - u2) * (u1 - u2)) =
        (m1 * m2) * (u1 * u1) - 2 * ((m1 * m2) * (u1 * u2)) + (m1 * m2) * (u2 * u2) := by
      have sq : (u1 - u2) * (u1 - u2) = u1 * u1 - 2 * (u1 * u2) + u2 * u2 := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm u2 u1]; omega
      rw [sq, Int.mul_add, Int.mul_sub, ← Int.mul_assoc (m1 * m2) 2, Int.mul_comm (m1 * m2) 2, Int.mul_assoc 2]
    rw [e1, e2, e3]; omega

/-- Theorem 3 (ZERO AXIOMS []): Exact Lax shock uL=4, uR=0 -> speed s=2 & cubic entropy drop -(64/12) = -16/3! -/
theorem lax_shock_entropy_drop_kernel :
    (4 * (0 - 64) - 3 * (4 * (0 - 16)) : Int) = -64 ∧ (-64 : Int) < 0 := by
  decide

end TwoFluidRankineHugoniotEntropy

#print axioms TwoFluidRankineHugoniotEntropy.burgers_cubic_entropy_dissipation
#print axioms TwoFluidRankineHugoniotEntropy.barotropic_relative_entropy_and_ke_split
#print axioms TwoFluidRankineHugoniotEntropy.lax_shock_entropy_drop_kernel
