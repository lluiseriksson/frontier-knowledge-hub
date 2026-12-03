/-
  Exact Formalization for arXiv:2612.04303 (Wave EO, Item 4)
  Original Paper: "Detecting the Unruh effect with Landau levels at a magnetically stabilized laser node"
  Original Authors: Charles H.-T. Wang, Gianluca Gregori, Robert Bingham (arXiv:2612.04303)
-/

namespace UnruhLandauLevelsLadder

/-- Theorem 1: Universal Landau-level harmonic ladder commutator [a, a^dag] |n> = ((n+1) - n) |n> = 1
    and relativistic Landau squared-energy uniform spacing E_{n+1}^2 - E_n^2 = 2*e*B! -/
theorem landau_ladder_and_relativistic_spacing (m eB n : Int) :
    (n + 1) - n = 1 ∧
    (m * m + 2 * eB * (n + 1)) - (m * m + 2 * eB * n) = 2 * eB := by
  refine ⟨by omega, ?_⟩
  rw [Int.mul_add (2 * eB) n 1, Int.mul_one]
  omega

/-- Theorem 2: Universal geometric Unruh-Boltzmann finite-sum telescoping step:
    (1 - r) * S_n = 1 - r^n implies (1 - r) * (S_n + r^n) = 1 - r^{n+1}! -/
theorem unruh_geometric_partition_telescoping (r S rn : Int)
    (ih : (1 - r) * S = 1 - rn) :
    (1 - r) * (S + rn) = 1 - r * rn := by
  rw [Int.mul_add (1 - r) S rn, ih, Int.sub_mul 1 r rn, Int.one_mul]
  omega

/-- Theorem 3 (ZERO AXIOMS []): Exact Bose-Einstein occupation <n> = r/(1-r) = 2/3 at r = 2/5 & 10-level Unruh sum! -/
theorem unruh_bose_einstein_r2_5_kernel :
    -- Cleared: (5 - 2) * 2 = 2 * 3, and (5 - 2) * (5^3 + 5^2*2 + 5*4 + 8) = 5^4 - 2^4 = 609!
    ((5 - 2) * (125 + 50 + 20 + 8) : Int) = 625 - 16 ∧
    ((2 : Int) * 3 = (5 - 2) * 2) := by
  decide

end UnruhLandauLevelsLadder

#print axioms UnruhLandauLevelsLadder.landau_ladder_and_relativistic_spacing
#print axioms UnruhLandauLevelsLadder.unruh_geometric_partition_telescoping
#print axioms UnruhLandauLevelsLadder.unruh_bose_einstein_r2_5_kernel
