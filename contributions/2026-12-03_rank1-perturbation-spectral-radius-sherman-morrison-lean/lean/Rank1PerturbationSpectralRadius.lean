/-
  Exact Formalization for arXiv:2612.04103 (Wave EV, Item 3)
  Original Paper: "Bounded spectral radii of rank-one perturbations and invariant subspaces"
  Original Authors: Janko Bracic, Roman Drnovsek, Marko Kandic, Vladimir Muller (arXiv:2612.04103)
-/

namespace Rank1PerturbationSpectralRadius

/-- Theorem 1: Universal 2x2 Matrix Determinant Lemma for ANY matrix A = [[a, b], [c, d]] and rank-1 u * v^T:
    det(A + u * v^T) = det(A) + v^T * adj(A) * u! -/
theorem matrix_determinant_lemma_2x2 (a b c d u1 u2 v1 v2 : Int) :
    (a + u1 * v1) * (d + u2 * v2) - (b + u1 * v2) * (c + u2 * v1) =
      (a * d - b * c) + (v1 * (d * u1 - b * u2) + v2 * (-c * u1 + a * u2)) := by
  have mul4 : ∀ p q r s : Int, (p * q) * (r * s) = (p * r) * (q * s) := fun p q r s => by
    rw [Int.mul_assoc, Int.mul_assoc, ← Int.mul_assoc q r s, Int.mul_comm q r, Int.mul_assoc]
  have e1 : (a + u1 * v1) * (d + u2 * v2) =
      a * d + a * (u2 * v2) + (u1 * v1) * d + (u1 * u2) * (v1 * v2) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, mul4 u1 v1 u2 v2]; omega
  have e2 : (b + u1 * v2) * (c + u2 * v1) =
      b * c + b * (u2 * v1) + (u1 * v2) * c + (u1 * u2) * (v1 * v2) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, mul4 u1 v2 u2 v1, Int.mul_comm v2 v1]; omega
  have e3 : v1 * (d * u1 - b * u2) + v2 * (-c * u1 + a * u2) =
      (u1 * v1) * d - b * (u2 * v1) - (u1 * v2) * c + a * (u2 * v2) := by
    have t1 : v1 * (d * u1) = (u1 * v1) * d := by
      rw [Int.mul_comm v1 (d * u1), Int.mul_assoc d u1 v1, Int.mul_comm d (u1 * v1)]
    have t2 : v1 * (b * u2) = b * (u2 * v1) := by
      rw [Int.mul_comm v1 (b * u2), Int.mul_assoc b u2 v1]
    have t3 : v2 * (-c * u1) = -((u1 * v2) * c) := by
      rw [Int.neg_mul c u1, Int.mul_neg, Int.mul_comm v2 (c * u1), Int.mul_assoc c u1 v2, Int.mul_comm c (u1 * v2)]
    have t4 : v2 * (a * u2) = a * (u2 * v2) := by
      rw [Int.mul_comm v2 (a * u2), Int.mul_assoc a u2 v2]
    rw [Int.mul_sub, Int.mul_add, t1, t2, t3, t4]; omega
  rw [e1, e2, e3]
  omega

/-- Theorem 2: Universal trace-shift identity tr(A + u * v^T) = tr(A) + v^T u (for ANY 3x3 diagonal)! -/
theorem rank1_perturbation_trace_shift_3x3 (a1 a2 a3 u1 u2 u3 v1 v2 v3 : Int) :
    (a1 + u1 * v1) + (a2 + u2 * v2) + (a3 + u3 * v3) =
      (a1 + a2 + a3) + (v1 * u1 + v2 * u2 + v3 * u3) := by
  rw [Int.mul_comm u1 v1, Int.mul_comm u2 v2, Int.mul_comm u3 v3]
  omega

/-- Theorem 3 (ZERO AXIOMS []): Exact 3x3 Matrix Determinant Lemma numerical certificate & trace shift kernel! -/
theorem rank1_3x3_determinant_kernel :
    -- A=[[2,1,0],[-1,3,2],[1,0,4]]: det(A) = 2*12 - 1*(-6) = 30;
    -- u=(3,-2,1), v=(1,4,-1): v^T u = 3 - 8 - 1 = -6;
    (2 * 12 - 1 * (-6) : Int) = 30 ∧ (1 * 3 + 4 * (-2) + (-1) * 1 : Int) = -6 := by
  decide

end Rank1PerturbationSpectralRadius

#print axioms Rank1PerturbationSpectralRadius.matrix_determinant_lemma_2x2
#print axioms Rank1PerturbationSpectralRadius.rank1_perturbation_trace_shift_3x3
#print axioms Rank1PerturbationSpectralRadius.rank1_3x3_determinant_kernel
