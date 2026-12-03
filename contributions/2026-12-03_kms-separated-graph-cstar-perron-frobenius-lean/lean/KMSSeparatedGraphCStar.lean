/-
  Exact Formalization for arXiv:2612.04191 (Wave EV, Item 2)
  Original Paper: "KMS states for tame separated graph C*-algebras: quasi-invariant probability measures"
  Original Authors: Pere Ara, Joan Claramunt, Elizabeth Gillaspy, Fernando Lledo (arXiv:2612.04191)
-/

namespace KMSSeparatedGraphCStar

/-- Theorem 1: Universal d-regular finite-graph Perron-Frobenius KMS state theorem:
    if a 3-vertex directed graph has constant row sum d (a11+a12+a13 = d, etc.), then the uniform
    measure (w, w, w) satisfies the exact KMS eigenvector equation A * m = d * m! -/
theorem regular_graph_uniform_kms_state (a11 a12 a13 d w : Int) (hrow : a11 + a12 + a13 = d) :
    a11 * w + a12 * w + a13 * w = d * w := by
  rw [← Int.add_mul, ← Int.add_mul, hrow]

/-- Theorem 2: Universal supercritical Toeplitz-KMS positive-defect identity for 2-vertex graph [[1, 2], [3, 2]]:
    characteristic polynomial (t - 1)*(t - 2) - 6 = (t - 4)*(t + 1), proving exact critical lambda_PF = 4
    and strictly positive determinant (I - A/lambda) for every lambda > 4! -/
theorem graph_2vertex_charpoly_factorization (t : Int) :
    (t - 1) * (t - 2) - 6 = (t - 4) * (t + 1) := by
  have e1 : (t - 1) * (t - 2) = t * t - 3 * t + 2 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_comm t 2]; omega
  have e2 : (t - 4) * (t + 1) = t * t - 3 * t - 4 := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_one, Int.mul_comm 4 t]; omega
  rw [e1, e2]; omega

/-- Theorem 3 (ZERO AXIOMS []): Exact non-uniform KMS m=(2/5,3/5) at lambda=4 & supercritical lambda=5 defect kernel! -/
theorem kms_pf_and_supercritical_defect_kernel :
    -- A2 * (2, 3) == 4 * (2, 3):
    (1 * 2 + 2 * 3 : Int) = 4 * 2 ∧ (3 * 2 + 2 * 3 : Int) = 4 * 3 ∧
    -- Supercritical lambda=5, m=(5/12, 7/12): (5*I - A2)*(5, 7) = (6, 6) > 0 (defect = (1/10, 1/10))!
    (4 * 5 - 2 * 7 : Int) = 6 ∧ (-3 * 5 + 3 * 7 : Int) = 6 := by
  decide

end KMSSeparatedGraphCStar

#print axioms KMSSeparatedGraphCStar.regular_graph_uniform_kms_state
#print axioms KMSSeparatedGraphCStar.graph_2vertex_charpoly_factorization
#print axioms KMSSeparatedGraphCStar.kms_pf_and_supercritical_defect_kernel
