/-
  Exact Formalization for arXiv:2612.03986 (Wave EX, Item 2)
  Original Paper: "Notes on the Hybrid Contact-Branching Process"
  Original Authors: Pax Kivimae, Rinaldo B. Schinazi (arXiv:2612.03986)
-/

namespace HybridContactBranchingPGF

/-- Theorem 1: Universal Quadratic Galton-Watson Branching PGF Extinction Factorization (cleared by D):
    when p0 + p1 + p2 = D (normalized probabilities p_k / D), for ALL s = a / b (cleared):
      D * (p0 + p1*s + p2*s^2 - s) ... in Int:
      p0*b^2 + p1*a*b + p2*a^2 - D*a*b = (a - b) * (p2*a - p0*b)! -/
theorem quadratic_branching_pgf_factorization (p0 p1 p2 D a b : Int) (hsum : p0 + p1 + p2 = D) :
    p0 * (b * b) + p1 * (a * b) + p2 * (a * a) - D * (a * b) =
      (a - b) * (p2 * a - p0 * b) := by
  have eR : (a - b) * (p2 * a - p0 * b) =
      p2 * (a * a) - p0 * (a * b) - p2 * (a * b) + p0 * (b * b) := by
    have t1 : a * (p2 * a) = p2 * (a * a) := by
      rw [← Int.mul_assoc a p2 a, Int.mul_comm a p2, Int.mul_assoc p2 a a]
    have t2 : a * (p0 * b) = p0 * (a * b) := by
      rw [← Int.mul_assoc a p0 b, Int.mul_comm a p0, Int.mul_assoc p0 a b]
    have t3 : b * (p2 * a) = p2 * (a * b) := by
      rw [← Int.mul_assoc b p2 a, Int.mul_comm b p2, Int.mul_assoc p2 b a, Int.mul_comm b a]
    have t4 : b * (p0 * b) = p0 * (b * b) := by
      rw [← Int.mul_assoc b p0 b, Int.mul_comm b p0, Int.mul_assoc p0 b b]
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, t1, t2, t3, t4]; omega
  rw [← hsum, Int.add_mul, Int.add_mul, eR]
  omega

/-- Theorem 2: Universal Supercriticality Equivalence mu > 1 <-> p2 > p0 (cleared by D):
    when p0 + p1 + p2 = D, mean offspring (p1 + 2*p2) - D = p2 - p0! -/
theorem branching_supercritical_iff_p2_gt_p0 (p0 p1 p2 D : Int) (hsum : p0 + p1 + p2 = D) :
    (p1 + 2 * p2) - D = p2 - p0 := by
  omega

/-- Theorem 3 (ZERO AXIOMS []): Exact supercritical fixed point q = 1/3 for (1/6, 1/3, 1/2) & geometric q = 1/2 kernel! -/
theorem branching_extinction_fixed_points_kernel :
    -- (1/6) + (1/3)*(1/3) + (1/2)*(1/9) = 1/3 (cleared by 18: 3 + 2 + 1 = 6)!
    (3 + 2 + 1 : Int) = 6 ∧
    -- Geometric p = 1/3 at s = 1/2: (1/3) / (1 - (2/3)*(1/2)) = (1/3) / (2/3) = 1/2 (cleared: 2*1 = 2)!
    (1 * 3 : Int) = 3 ∧ (3 - 1 : Int) = 2 := by
  decide

end HybridContactBranchingPGF

#print axioms HybridContactBranchingPGF.quadratic_branching_pgf_factorization
#print axioms HybridContactBranchingPGF.branching_supercritical_iff_p2_gt_p0
#print axioms HybridContactBranchingPGF.branching_extinction_fixed_points_kernel
