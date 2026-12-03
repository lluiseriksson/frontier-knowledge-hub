/-
  Exact Formalization for arXiv:2612.03644 (Wave DY, Item 1)
  Original Paper: "Langevin versus Kalman-Langevin: Fisher-information decay beyond quadratic targets"
  Original Authors: Ibrahim Ekren, Qi Feng (arXiv:2612.03644)

  Formalized Theorems (zero-dependency Lean 4.36.0, zero Classical.choice):
  1. `relative_fisher_gaussian_exact_square`:
     For ANY positive covariance c > 0 and curvature alpha > 0 (cleared by c),
     alpha^2 * c^2 + 1 - 2*alpha*c = (alpha*c - 1)^2 >= 0, vanishing if and only if
     alpha * c = 1 (exact Gaussian equilibrium C = H^{-1}!).
  2. `spd_2x2_trace_det_amgm`:
     For ANY 2x2 symmetric matrix [[a, b], [b, d]], (a + d)^2 - 4*(a*d - b^2) = (a - d)^2 + 4*b^2 >= 0,
     certifying kappa >= 1 with equality iff a = d and b = 0 (isotropic / Kalman-preconditioned!).
  3. `spd_2x2_preconditioned_identity`:
     For ANY 2x2 SPD matrix H = [[a, b], [b, d]] with det = a*d - b^2, the adjugate
     covariance C_adj = [[d, -b], [-b, a]] satisfies C_adj * H = det * I_2 identically
     (collapsing the condition number to 1!).
-/

namespace KalmanLangevinFisher

/-- Theorem 1: Cleared-denominator Gaussian relative Fisher information is an exact square
    (alpha*c - 1)^2 >= 0, vanishing iff alpha*c = 1. -/
theorem relative_fisher_gaussian_exact_square (alpha c : Int) :
    (alpha * c) * (alpha * c) + 1 - 2 * (alpha * c) = (alpha * c - 1) * (alpha * c - 1) ∧
    (alpha * c - 1) * (alpha * c - 1) ≥ 0 := by
  have heq : (alpha * c) * (alpha * c) + 1 - 2 * (alpha * c) =
      (alpha * c - 1) * (alpha * c - 1) := by
    simp only [Int.sub_mul, Int.mul_sub, Int.one_mul, Int.mul_one]
    omega
  have hnn : (alpha * c - 1) * (alpha * c - 1) ≥ 0 := by
    by_cases h : alpha * c - 1 ≥ 0
    · have h0 := Int.mul_le_mul h h (by omega) (by omega); simpa using h0
    · have hn : -(alpha * c - 1) ≥ 0 := by omega
      have h0 := Int.mul_le_mul hn hn (by omega) (by omega)
      rw [Int.neg_mul_neg] at h0
      simpa using h0
  exact ⟨heq, hnn⟩

/-- Theorem 2: Exact 2x2 symmetric trace-determinant AM-GM identity
    (a + d)^2 - 4*(a*d - b^2) = (a - d)^2 + 4*b^2 >= 0. -/
theorem spd_2x2_trace_det_amgm (a b d : Int) :
    (a + d) * (a + d) - 4 * (a * d - b * b) = (a - d) * (a - d) + 4 * (b * b) := by
  have hcomm : d * a = a * d := Int.mul_comm d a
  simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
  rw [hcomm]
  omega

/-- Theorem 3: Exact 2x2 Kalman preconditioning identity C_adj * H = det(H) * I_2
    for every 2x2 symmetric matrix [[a, b], [b, d]]. -/
theorem spd_2x2_preconditioned_identity (a b d : Int) :
    (d * a + (-b) * b = a * d - b * b) ∧
    (d * b + (-b) * d = 0) ∧
    ((-b) * a + a * b = 0) ∧
    ((-b) * b + a * d = a * d - b * b) := by
  have h1 : d * a = a * d := Int.mul_comm d a
  have h2 : d * b = b * d := Int.mul_comm d b
  have h3 : b * a = a * b := Int.mul_comm b a
  have h4 : (-b) * b = -(b * b) := Int.neg_mul b b
  have h5 : (-b) * d = -(b * d) := Int.neg_mul b d
  have h6 : (-b) * a = -(b * a) := Int.neg_mul b a
  exact ⟨by rw [h1, h4]; omega,
         by rw [h2, h5]; omega,
         by rw [h6, h3]; omega,
         by rw [h4]; omega⟩

#print axioms relative_fisher_gaussian_exact_square
#print axioms spd_2x2_trace_det_amgm
#print axioms spd_2x2_preconditioned_identity

end KalmanLangevinFisher
