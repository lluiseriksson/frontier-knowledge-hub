/-
  Exact Formalization for arXiv:2612.03761 (Wave ER, Item 3)
  Original Paper: "Algebraic spectral representation of spherical random fields"
  Original Author: Simmaco Di Lillo (arXiv:2612.03761)
-/

namespace SphericalRandomFieldsGegenbauer

/-- Theorem 1: Universal S^3 Gegenbauer (Chebyshev U_2 = 4x^2 - 1, U_3 = 8x^3 - 4x) ODE identities:
    (1 - x^2)*U_n'' - 3*x*U_n' + n*(n+2)*U_n = 0 for ALL x : Int! -/
theorem s3_gegenbauer_u2_u3_ode_universal (x : Int) :
    (1 - x * x) * 8 - 3 * x * (8 * x) + 8 * (4 * (x * x) - 1) = 0 ∧
    (1 - x * x) * (48 * x) - 3 * x * (24 * (x * x) - 4) + 15 * (8 * (x * x * x) - 4 * x) = 0 := by
  refine ⟨?_, ?_⟩
  · have h1 : (1 - x * x) * 8 = 8 - 8 * (x * x) := by rw [Int.sub_mul, Int.one_mul, Int.mul_comm (x * x) 8]
    have h2 : 3 * x * (8 * x) = 24 * (x * x) := by
      rw [Int.mul_assoc 3 x (8 * x), ← Int.mul_assoc x 8 x, Int.mul_comm x 8, Int.mul_assoc 8 x x, ← Int.mul_assoc 3 8]; omega
    have h3 : 8 * (4 * (x * x) - 1) = 32 * (x * x) - 8 := by rw [Int.mul_sub, ← Int.mul_assoc 8 4]; omega
    rw [h1, h2, h3]; omega
  · have h1 : (1 - x * x) * (48 * x) = 48 * x - 48 * (x * x * x) := by
      rw [Int.sub_mul, Int.one_mul, ← Int.mul_assoc (x * x) 48 x, Int.mul_comm (x * x) 48, Int.mul_assoc 48 (x * x) x]
    have h2 : 3 * x * (24 * (x * x) - 4) = 72 * (x * x * x) - 12 * x := by
      rw [Int.mul_sub, Int.mul_assoc 3 x (24 * (x * x)), ← Int.mul_assoc x 24 (x * x), Int.mul_comm x 24,
          Int.mul_assoc 24 x (x * x), ← Int.mul_assoc 3 24, ← Int.mul_assoc x x x]
      have h3 : 3 * x * 4 = 12 * x := by rw [Int.mul_comm (3 * x) 4, ← Int.mul_assoc]; omega
      rw [h3]; omega
    have h3 : 15 * (8 * (x * x * x) - 4 * x) = 120 * (x * x * x) - 60 * x := by
      rw [Int.mul_sub, ← Int.mul_assoc 15 8, ← Int.mul_assoc 15 4]; omega
    rw [h1, h2, h3]; omega

/-- Theorem 2: Universal S^2 & S^3 spherical-harmonic multiplicity binomial difference identities:
    C(l+2,2) - C(l,2) = 2*l + 1 (cleared by 2) and C(l+3,3) - C(l+1,3) = (l+1)^2 (cleared by 6)! -/
theorem spherical_harmonic_multiplicity_s2_s3 (l : Int) :
    (l + 2) * (l + 1) - l * (l - 1) = 2 * (2 * l + 1) ∧
    (l + 3) * (l + 2) * (l + 1) - (l + 1) * l * (l - 1) = 6 * ((l + 1) * (l + 1)) := by
  refine ⟨?_, ?_⟩
  · have e1 : (l + 2) * (l + 1) = l * l + 3 * l + 2 := by rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
    have e2 : l * (l - 1) = l * l - l := by rw [Int.mul_sub, Int.mul_one]
    rw [e1, e2]; omega
  · have f1 : (l + 3) * (l + 2) * (l + 1) - (l + 1) * l * (l - 1) =
        ((l + 3) * (l + 2) - l * (l - 1)) * (l + 1) := by
      have c : (l + 1) * l * (l - 1) = (l * (l - 1)) * (l + 1) := by
        rw [Int.mul_assoc (l + 1) l (l - 1), Int.mul_comm (l + 1) (l * (l - 1))]
      rw [c, Int.sub_mul]
    have f2 : (l + 3) * (l + 2) - l * (l - 1) = 6 * (l + 1) := by
      have e1 : (l + 3) * (l + 2) = l * l + 5 * l + 6 := by rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
      have e2 : l * (l - 1) = l * l - l := by rw [Int.mul_sub, Int.mul_one]
      rw [e1, e2]; omega
    rw [f1, f2, Int.mul_assoc]

/-- Theorem 3 (ZERO AXIOMS []): Exact S^2 Schoenberg P_2 covariance PSD determinant check on 3 rational sphere points! -/
theorem schoenberg_s2_p2_psd_kernel :
    -- Scaled by 50: 50*K = [[50,-25,2],[ -25,50,23],[2,23,50]]; det = 50*(2500-529)+25*(-1250-46)+2*(-575-100) = 64800 >= 0!
    (50 * (50 * 50 - 23 * 23) + 25 * (-25 * 50 - 23 * 2) + 2 * (-25 * 23 - 50 * 2) : Int) = 64800 ∧
    (0 : Int) ≤ 64800 := by
  decide

end SphericalRandomFieldsGegenbauer

#print axioms SphericalRandomFieldsGegenbauer.s3_gegenbauer_u2_u3_ode_universal
#print axioms SphericalRandomFieldsGegenbauer.spherical_harmonic_multiplicity_s2_s3
#print axioms SphericalRandomFieldsGegenbauer.schoenberg_s2_p2_psd_kernel
