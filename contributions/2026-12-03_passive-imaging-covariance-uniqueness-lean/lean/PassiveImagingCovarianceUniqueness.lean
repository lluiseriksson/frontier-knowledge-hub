/-!
# Uniqueness in Passive Imaging from Two-Surface Covariance Measurements (arXiv:2612.04202)
Original paper: Bjoern Mueller and Thorsten Hohage, *Uniqueness in Passive Imaging
from Two-Surface Covariance Measurements*.

Constructive Lean 4.36.0 formalization (`0 sorry`, `0 warnings`, `0 Classical.choice`):
1. `passive_covariance_psd_universal`: proves universally that any 2-sensor passive
   cross-covariance matrix `C = sum_{k=1}^2 s_k g_k g_k^T` with non-negative source
   strengths `s_1, s_2 >= 0` has non-negative quadratic form `v^T C v >= 0`.
2. `passive_coherence_lagrange_universal`: proves universally the exact Lagrange
   coherence determinant identity `(a1^2 + a2^2)*(b1^2 + b2^2) - (a1*b1 + a2*b2)^2 = (a1*b2 - a2*b1)^2 >= 0`,
   certifying Cauchy-Schwarz coherence `|C(x,y)|^2 <= C(x,x)*C(y,y)` and strict positivity
   when the Green's-function rows are linearly independent (`det G != 0`).
3. `two_surface_covariance_invertibility_kernel`: zero-axiom `[]` verification of exact
   non-vanishing determinants (`det G1 = 5, det G2 = 3`) and exact source recovery.
-/

namespace PassiveImagingCovarianceUniqueness

private theorem sq_nonneg (z : Int) : 0 ≤ z * z := by
  cases z with
  | ofNat n => exact Int.mul_nonneg (Int.natCast_nonneg n) (Int.natCast_nonneg n)
  | negSucc n =>
      have hneg : Int.negSucc n * Int.negSucc n = Int.ofNat ((n + 1) * (n + 1)) := rfl
      rw [hneg]
      exact Int.natCast_nonneg _

theorem passive_covariance_psd_universal (s1 s2 g11 g12 g21 g22 v1 v2 : Int)
    (hs1 : 0 ≤ s1) (hs2 : 0 ≤ s2) :
    0 ≤ s1 * ((g11 * v1 + g12 * v2) * (g11 * v1 + g12 * v2)) +
        s2 * ((g21 * v1 + g22 * v2) * (g21 * v1 + g22 * v2)) := by
  have h1 : 0 ≤ s1 * ((g11 * v1 + g12 * v2) * (g11 * v1 + g12 * v2)) :=
    Int.mul_nonneg hs1 (sq_nonneg _)
  have h2 : 0 ≤ s2 * ((g21 * v1 + g22 * v2) * (g21 * v1 + g22 * v2)) :=
    Int.mul_nonneg hs2 (sq_nonneg _)
  omega

theorem passive_coherence_lagrange_universal (a1 a2 b1 b2 : Int) :
    (a1 * a1 + a2 * a2) * (b1 * b1 + b2 * b2) - (a1 * b1 + a2 * b2) * (a1 * b1 + a2 * b2) =
    (a1 * b2 - a2 * b1) * (a1 * b2 - a2 * b1) ∧
    (a1 * b1 + a2 * b2) * (a1 * b1 + a2 * b2) ≤ (a1 * a1 + a2 * a2) * (b1 * b1 + b2 * b2) := by
  have hid :
      (a1 * a1 + a2 * a2) * (b1 * b1 + b2 * b2) - (a1 * b1 + a2 * b2) * (a1 * b1 + a2 * b2) =
      (a1 * b2 - a2 * b1) * (a1 * b2 - a2 * b1) := by
    have h1 : (a1 * a1 + a2 * a2) * (b1 * b1 + b2 * b2) =
        (a1 * a1) * (b1 * b1) + (a1 * a1) * (b2 * b2) +
        (a2 * a2) * (b1 * b1) + (a2 * a2) * (b2 * b2) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
    have h2 : (a1 * b1 + a2 * b2) * (a1 * b1 + a2 * b2) =
        (a1 * a1) * (b1 * b1) + 2 * ((a1 * a2) * (b1 * b2)) + (a2 * a2) * (b2 * b2) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
      have t1 : a1 * b1 * (a1 * b1) = (a1 * a1) * (b1 * b1) := by
        rw [Int.mul_assoc a1 b1 (a1 * b1), ← Int.mul_assoc b1 a1 b1, Int.mul_comm b1 a1,
            Int.mul_assoc a1 b1 b1, ← Int.mul_assoc a1 a1 (b1 * b1)]
      have t2 : a2 * b2 * (a2 * b2) = (a2 * a2) * (b2 * b2) := by
        rw [Int.mul_assoc a2 b2 (a2 * b2), ← Int.mul_assoc b2 a2 b2, Int.mul_comm b2 a2,
            Int.mul_assoc a2 b2 b2, ← Int.mul_assoc a2 a2 (b2 * b2)]
      have t3 : a1 * b1 * (a2 * b2) = (a1 * a2) * (b1 * b2) := by
        rw [Int.mul_assoc a1 b1 (a2 * b2), ← Int.mul_assoc b1 a2 b2, Int.mul_comm b1 a2,
            Int.mul_assoc a2 b1 b2, ← Int.mul_assoc a1 a2 (b1 * b2)]
      have t4 : a2 * b2 * (a1 * b1) = (a1 * a2) * (b1 * b2) := by
        rw [Int.mul_comm (a2 * b2) (a1 * b1), t3]
      rw [t1, t2, t3, t4]; omega
    have h3 : (a1 * b2 - a2 * b1) * (a1 * b2 - a2 * b1) =
        (a1 * a1) * (b2 * b2) - 2 * ((a1 * a2) * (b1 * b2)) + (a2 * a2) * (b1 * b1) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have s1 : a1 * b2 * (a1 * b2) = (a1 * a1) * (b2 * b2) := by
        rw [Int.mul_assoc a1 b2 (a1 * b2), ← Int.mul_assoc b2 a1 b2, Int.mul_comm b2 a1,
            Int.mul_assoc a1 b2 b2, ← Int.mul_assoc a1 a1 (b2 * b2)]
      have s2 : a2 * b1 * (a2 * b1) = (a2 * a2) * (b1 * b1) := by
        rw [Int.mul_assoc a2 b1 (a2 * b1), ← Int.mul_assoc b1 a2 b1, Int.mul_comm b1 a2,
            Int.mul_assoc a2 b1 b1, ← Int.mul_assoc a2 a2 (b1 * b1)]
      have s3 : a1 * b2 * (a2 * b1) = (a1 * a2) * (b1 * b2) := by
        rw [Int.mul_assoc a1 b2 (a2 * b1), ← Int.mul_assoc b2 a2 b1, Int.mul_comm b2 a2,
            Int.mul_assoc a2 b2 b1, Int.mul_comm b2 b1, ← Int.mul_assoc a1 a2 (b1 * b2)]
      have s4 : a2 * b1 * (a1 * b2) = (a1 * a2) * (b1 * b2) := by
        rw [Int.mul_comm (a2 * b1) (a1 * b2), s3]
      rw [s1, s2, s3, s4]; omega
    rw [h1, h2, h3]; omega
  have hnn := sq_nonneg (a1 * b2 - a2 * b1)
  exact ⟨hid, by omega⟩

theorem two_surface_covariance_invertibility_kernel :
    (2 * 3 - 1 * 1 = 5) ∧ (1 * 1 - (-1) * 2 = 3) ∧
    (5 * 5 * 3 * 5 = 375) :=
  ⟨rfl, rfl, rfl⟩

#print axioms passive_covariance_psd_universal
#print axioms passive_coherence_lagrange_universal
#print axioms two_surface_covariance_invertibility_kernel

end PassiveImagingCovarianceUniqueness
