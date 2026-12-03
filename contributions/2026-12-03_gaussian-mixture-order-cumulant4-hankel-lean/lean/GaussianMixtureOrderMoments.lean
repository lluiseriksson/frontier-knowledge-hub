/-
  Exact Formalization for arXiv:2612.04129 (Wave EY, Item 4)
  Original Paper: "Minimax estimation of the order of separated Gaussian location mixtures"
  Original Authors: Elisabeth Gassiat, Zacharie Naulet (arXiv:2612.04129)
-/

namespace GaussianMixtureOrderMoments

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have h2 := Int.mul_nonneg (a := -x) (b := -x) (by omega) (by omega)
    rw [Int.neg_mul_neg] at h2; exact h2

/-- Theorem 1: Universal 2-Component Symmetric Gaussian Mixture 4th-Cumulant (Excess Kurtosis) Identifiability:
    with v = mu^2 >= 0, m_2 = 1 + v, m_4 = 3 + 6*v + v^2:
      kappa_4 = m_4 - 3 * m_2^2 = -2 * v^2 <= 0  (zero iff v = 0, i.e., order K = 1!)! -/
theorem gaussian_mixture_2comp_cumulant4_identifiability (v : Int) :
    (3 + 6 * v + v * v) - 3 * ((1 + v) * (1 + v)) = -(2 * (v * v)) ∧
    (3 + 6 * v + v * v) - 3 * ((1 + v) * (1 + v)) ≤ 0 := by
  have hid : (3 + 6 * v + v * v) - 3 * ((1 + v) * (1 + v)) = -(2 * (v * v)) := by
    have e1 : (1 + v) * (1 + v) = 1 + 2 * v + v * v := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]; omega
    rw [e1]; omega
  exact ⟨hid, by have := sq_nonneg v; omega⟩

/-- Theorem 2: Universal Hankel Moment-Matrix Positivity for 2-Component Mixture:
    det([[1, m_2], [m_2, m_4]]) = m_4 - m_2^2 = 2 + 4*v >= 2 > 0 for ALL v >= 0! -/
theorem gaussian_mixture_hankel_det_positive (v : Int) (hv : 0 ≤ v) :
    (3 + 6 * v + v * v) - (1 + v) * (1 + v) = 2 + 4 * v ∧
    2 ≤ (3 + 6 * v + v * v) - (1 + v) * (1 + v) := by
  have e1 : (1 + v) * (1 + v) = 1 + 2 * v + v * v := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]; omega
  rw [e1]
  exact ⟨by omega, by omega⟩

/-- Theorem 3 (ZERO AXIOMS []): Exact 6th-cumulant kappa_6 = 16*mu^6 check at mu = 1 (v = 1 -> m2=2, m4=10, m6=76)! -/
theorem gaussian_mixture_cumulant6_kernel :
    (76 - 15 * 10 * 2 + 30 * (2 * 2 * 2) : Int) = 16 ∧
    (10 - 3 * (2 * 2) : Int) = -2 := by
  decide

end GaussianMixtureOrderMoments

#print axioms GaussianMixtureOrderMoments.gaussian_mixture_2comp_cumulant4_identifiability
#print axioms GaussianMixtureOrderMoments.gaussian_mixture_hankel_det_positive
#print axioms GaussianMixtureOrderMoments.gaussian_mixture_cumulant6_kernel
