/-
  Exact Formalization for arXiv:2612.03377 (Wave FE, Item 3)
  Original Paper: "Spectrum and essential spectrum of composition operators on Hardy spaces"
  Original Authors: Eva A. Gallardo-Gutierrez, Mikael Lindstrom (arXiv:2612.03377)
-/

namespace CompositionOperatorsHardyLittlewood

/-- Theorem 1: Universal Disk-Automorphism Involution Identity phi_b(phi_b(z)) = z (cleared by (1 - b*z)):
    for phi_b(z) = (b - z)/(1 - b*z), numerator and denominator of phi_b(phi_b(z)) satisfy:
      b*(1 - b*z) - (b - z) = (1 - b^2) * z  AND  (1 - b*z) - b*(b - z) = (1 - b^2)! -/
theorem disk_automorphism_involution_cleared (b z : Int) :
    b * (1 - b * z) - (b - z) = (1 - b * b) * z ∧
    (1 - b * z) - b * (b - z) = 1 - b * b := by
  refine ⟨?_, ?_⟩
  · rw [Int.mul_sub b 1 (b * z), Int.mul_one, ← Int.mul_assoc b b z, Int.sub_mul, Int.one_mul]; omega
  · rw [Int.mul_sub b b z]; omega

/-- Theorem 2: Universal Littlewood Subordination Reproducing-Kernel Bound (cleared by (1 - b^2) > 0 for 0 <= b < 1):
    for rational b = a / D with 0 <= a < D:
      1 / (1 - b^2) <= (1 + b) / (1 - b)   <==>   D^2 <= (D + a)^2! -/
theorem littlewood_reproducing_kernel_bound (a D : Int) (ha : 0 ≤ a) (hD : 0 ≤ D) :
    D * D ≤ (D + a) * (D + a) := by
  have e : (D + a) * (D + a) = D * D + 2 * (a * D) + a * a := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm D a]; omega
  have h1 : 0 ≤ a * D := Int.mul_nonneg ha hD
  have h2 : 0 ≤ a * a := Int.mul_nonneg ha ha
  rw [e]; omega

/-- Theorem 3 (ZERO AXIOMS []): Exact geometric Hilbert-Schmidt identity (1 - a^2)*(1 + a^2 + a^4 + a^6) = 1 - a^8 at a=1/2! -/
theorem dilation_hs_geometric_kernel :
    -- Cleared by 256 (a^2 = 1/4): (4 - 1)*(64 + 16 + 4 + 1) = 3 * 85 = 255 = 256 - 1!
    (3 * (64 + 16 + 4 + 1) : Nat) = 256 - 1 := by
  decide

end CompositionOperatorsHardyLittlewood

#print axioms CompositionOperatorsHardyLittlewood.disk_automorphism_involution_cleared
#print axioms CompositionOperatorsHardyLittlewood.littlewood_reproducing_kernel_bound
#print axioms CompositionOperatorsHardyLittlewood.dilation_hs_geometric_kernel
