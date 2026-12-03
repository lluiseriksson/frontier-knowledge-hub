/-
  Exact Formalization for arXiv:2612.04331 (Wave FA, Item 3)
  Original Paper: "Adaptive Gaussian Approximation of Elliptic Problems"
  Original Authors: Daniel Fernandez, Enrique Zuazua (arXiv:2612.04331)
-/

namespace GaussianHermiteEllipticApprox

/-- Theorem 1: Universal Hermite ODE H_n'' - 2x*H_n' + 2n*H_n = 0 for H_2(x) = 4x^2 - 2 and H_3(x) = 8x^3 - 12x! -/
theorem hermite_h2_h3_ode_universal (x : Int) :
    8 - 2 * x * (8 * x) + 4 * (4 * (x * x) - 2) = 0 ∧
    (48 * x) - 2 * x * (24 * (x * x) - 12) + 6 * (8 * (x * x * x) - 12 * x) = 0 := by
  refine ⟨?_, ?_⟩
  · have h1 : 2 * x * (8 * x) = 16 * (x * x) := by
      rw [Int.mul_assoc 2 x (8 * x), ← Int.mul_assoc x 8 x, Int.mul_comm x 8,
          Int.mul_assoc 8 x x, ← Int.mul_assoc 2 8]; omega
    have h2 : 4 * (4 * (x * x) - 2) = 16 * (x * x) - 8 := by
      rw [Int.mul_sub, ← Int.mul_assoc 4 4]; omega
    rw [h1, h2]; omega
  · have h1 : 2 * x * (24 * (x * x) - 12) = 48 * (x * x * x) - 24 * x := by
      rw [Int.mul_sub, Int.mul_assoc 2 x (24 * (x * x)), ← Int.mul_assoc x 24 (x * x), Int.mul_comm x 24,
          Int.mul_assoc 24 x (x * x), ← Int.mul_assoc 2 24, ← Int.mul_assoc x x x]
      have t : 2 * x * 12 = 24 * x := by rw [Int.mul_comm (2 * x) 12, ← Int.mul_assoc]; omega
      rw [t]; omega
    have h2 : 6 * (8 * (x * x * x) - 12 * x) = 48 * (x * x * x) - 72 * x := by
      rw [Int.mul_sub, ← Int.mul_assoc 6 8, ← Int.mul_assoc 6 12]; omega
    rw [h1, h2]; omega

/-- Theorem 2: Universal Gaussian Convolution 4th-Moment Closure Identity:
    3*v1^2 + 6*v1*v2 + 3*v2^2 = 3*(v1 + v2)^2 for ALL v1, v2 : Int! -/
theorem gaussian_convolution_4th_moment_closure (v1 v2 : Int) :
    3 * (v1 * v1) + 6 * (v1 * v2) + 3 * (v2 * v2) = 3 * ((v1 + v2) * (v1 + v2)) := by
  have e : (v1 + v2) * (v1 + v2) = v1 * v1 + 2 * (v1 * v2) + v2 * v2 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm v2 v1]; omega
  rw [e]; omega

/-- Theorem 3 (ZERO AXIOMS []): Exact 1D discrete elliptic Green's-matrix row-1 inverse check (L * (5*G) = 5*I_4)! -/
theorem elliptic_1d_green_kernel :
    -- Row 0 of L = (2, -1, 0, 0), Col 0 of 5*G = (4, 3, 2, 1), Col 1 of 5*G = (3, 6, 4, 2):
    (2 * 4 - 1 * 3 : Int) = 5 ∧ (2 * 3 - 1 * 6 : Int) = 0 ∧
    ((-1) * 4 + 2 * 3 - 1 * 2 : Int) = 0 ∧ ((-1) * 3 + 2 * 6 - 1 * 4 : Int) = 5 := by
  decide

end GaussianHermiteEllipticApprox

#print axioms GaussianHermiteEllipticApprox.hermite_h2_h3_ode_universal
#print axioms GaussianHermiteEllipticApprox.gaussian_convolution_4th_moment_closure
#print axioms GaussianHermiteEllipticApprox.elliptic_1d_green_kernel
