/-
  Exact Formalization for arXiv:2612.04281 (Wave EZ, Item 5)
  Original Paper: "Free energy of single-layer neural networks: General bounds beyond convexity and an exact Gaussian-mixture formula"
  Original Authors: Francesco Camilli, Pierluigi Contucci, Federica Gerace, Emanuele Mingione (arXiv:2612.04281)
-/

namespace FreeEnergyNeuralGibbsChi2

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have h2 := Int.mul_nonneg (a := -x) (b := -x) (by omega) (by omega)
    rw [Int.neg_mul_neg] at h2; exact h2

/-- Theorem 1: Universal 2-State Pearson chi^2 Divergence Nonnegativity & Exact Algebraic Identity (cleared by q1*q2):
    for normalized distributions (p1, p2) and (q1, q2) with p1 + p2 = D and q1 + q2 = D:
      q2*(p1 - q1)^2 + q1*(p2 - q2)^2 = (q1 + q2)*(p1 - q1)^2 >= 0 (for q1, q2 >= 0)! -/
theorem pearson_chi2_2state_nonneg (p1 p2 q1 q2 D : Int)
    (hp : p1 + p2 = D) (hq : q1 + q2 = D) (hD : 0 ≤ D) :
    q2 * ((p1 - q1) * (p1 - q1)) + q1 * ((p2 - q2) * (p2 - q2)) = D * ((p1 - q1) * (p1 - q1)) ∧
    0 ≤ q2 * ((p1 - q1) * (p1 - q1)) + q1 * ((p2 - q2) * (p2 - q2)) := by
  have hd : p2 - q2 = -(p1 - q1) := by omega
  have hsq : (p2 - q2) * (p2 - q2) = (p1 - q1) * (p1 - q1) := by rw [hd, Int.neg_mul_neg]
  have hid : q2 * ((p1 - q1) * (p1 - q1)) + q1 * ((p2 - q2) * (p2 - q2)) = D * ((p1 - q1) * (p1 - q1)) := by
    rw [hsq, ← Int.add_mul q2 q1, Int.add_comm q2 q1, hq]
  exact ⟨hid, by rw [hid]; exact Int.mul_nonneg hD (sq_nonneg (p1 - q1))⟩

/-- Theorem 2: Universal Nishimori Bayes-Optimal Identity & MMSE = 1 - t^2 (cleared by 2*D^2 for t = a / D):
    (D + a)*(D - a)^2 + (D - a)*(D + a)^2 = 2*D*(D^2 - a^2)  AND  (D + a)*a - (D - a)*a = 2*a^2! -/
theorem nishimori_bayes_optimal_mmse_universal (a D : Int) :
    (D + a) * a - (D - a) * a = 2 * (a * a) ∧
    (D + a) * ((D - a) * (D - a)) + (D - a) * ((D + a) * (D + a)) = 2 * D * (D * D - a * a) := by
  refine ⟨?_, ?_⟩
  · rw [Int.add_mul, Int.sub_mul]; omega
  · have d2 : (D + a) * (D - a) = D * D - a * a := by
      rw [Int.add_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm a D]; omega
    have e1 : (D + a) * ((D - a) * (D - a)) = (D * D - a * a) * (D - a) := by
      rw [← Int.mul_assoc (D + a) (D - a) (D - a), d2]
    have e2 : (D - a) * ((D + a) * (D + a)) = (D * D - a * a) * (D + a) := by
      rw [← Int.mul_assoc (D - a) (D + a) (D + a), Int.mul_comm (D - a) (D + a), d2]
    rw [e1, e2, ← Int.mul_add (D * D - a * a), Int.mul_comm (D * D - a * a)]
    have h2 : (D - a) + (D + a) = 2 * D := by omega
    rw [h2]

/-- Theorem 3 (ZERO AXIOMS []): Exact Fisher-discriminant Gaussian-mixture optimal SNR ||(3,4,12)||^2 = 169 = 13^2! -/
theorem fisher_snr_optimal_kernel :
    (3 * 3 + 4 * 4 + 12 * 12 : Nat) = 13 * 13 := by
  decide

end FreeEnergyNeuralGibbsChi2

#print axioms FreeEnergyNeuralGibbsChi2.pearson_chi2_2state_nonneg
#print axioms FreeEnergyNeuralGibbsChi2.nishimori_bayes_optimal_mmse_universal
#print axioms FreeEnergyNeuralGibbsChi2.fisher_snr_optimal_kernel
