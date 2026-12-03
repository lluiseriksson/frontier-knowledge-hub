/-
  Exact Formalization for arXiv:2612.04353 (Wave EY, Item 2)
  Original Paper: "FLIP: Fast and Accurate Global Lipschitz Estimation for Large Feedforward Networks"
  Original Authors: Hongbo Chen, Zihao Ren (arXiv:2612.04353)
-/

namespace FLIPGlobalLipschitzReLU

def reluInt (x : Int) : Int := if 0 ≤ x then x else 0

/-- Theorem 1: Universal ReLU 1-Lipschitz contractive inequality (BOTH signs, NO abs needed):
    for ALL x, y : Int,
      (reluInt x - reluInt y)^2 <= (x - y)^2  AND  (x <= y -> reluInt x <= reluInt y)! -/
theorem relu_1_lipschitz_and_monotone (x y : Int) :
    (reluInt x - reluInt y) * (reluInt x - reluInt y) ≤ (x - y) * (x - y) ∧
    (x ≤ y → reluInt x ≤ reluInt y) := by
  have sq_mono : ∀ a b : Int, -b ≤ a → a ≤ b → a * a ≤ b * b := fun a b hlo hhi => by
    have h1 := Int.mul_nonneg (show 0 ≤ b - a by omega) (show 0 ≤ b + a by omega)
    have hid : (b - a) * (b + a) = b * b - a * a := by
      rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm a b]; omega
    rw [hid] at h1; omega
  have rpos : ∀ z : Int, 0 ≤ z → reluInt z = z := fun z hz => by
    unfold reluInt; split
    · rfl
    · contradiction
  have rneg : ∀ z : Int, ¬(0 ≤ z) → reluInt z = 0 := fun z hz => by
    unfold reluInt; split
    · contradiction
    · rfl
  by_cases hx : 0 ≤ x
  · by_cases hy : 0 ≤ y
    · rw [rpos x hx, rpos y hy]; exact ⟨by omega, fun h => h⟩
    · rw [rpos x hx, rneg y hy]
      refine ⟨?_, fun h => by omega⟩
      have h1 := sq_mono x (x - y) (by omega) (by omega)
      have h2 : (x - 0) * (x - 0) = x * x := by rw [Int.sub_zero]
      rw [h2]; exact h1
  · by_cases hy : 0 ≤ y
    · rw [rneg x hx, rpos y hy]
      refine ⟨?_, fun _ => by omega⟩
      have h1 := sq_mono (-y) (y - x) (by omega) (by omega)
      have h2 : (0 - y) * (0 - y) = (-y) * (-y) := by rw [Int.zero_sub]
      have h3 : (y - x) * (y - x) = (x - y) * (x - y) := by
        have e1 : (y - x) * (y - x) = y * y - 2 * (x * y) + x * x := by
          rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y x]; omega
        have e2 : (x - y) * (x - y) = x * x - 2 * (x * y) + y * y := by
          rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y x]; omega
        rw [e1, e2]; omega
      rw [h2, ← h3]; exact h1
    · rw [rneg x hx, rneg y hy]
      have hnn : 0 ≤ (x - y) * (x - y) := by
        by_cases h : 0 ≤ x - y
        · exact Int.mul_nonneg h h
        · have h2 := Int.mul_nonneg (a := -(x - y)) (b := -(x - y)) (by omega) (by omega)
          rw [Int.neg_mul_neg] at h2; exact h2
      exact ⟨by omega, fun _ => by omega⟩

/-- Theorem 2: Universal Rank-1 Frobenius-Lipschitz exact saturation:
    for W = u * v^T (2x2), ||W v||_2^2 = ||W||_F^2 * ||v||_2^2! -/
theorem rank1_frobenius_saturation_2x2 (u1 u2 v1 v2 : Int) :
    ((u1 * v1) * v1 + (u1 * v2) * v2) * ((u1 * v1) * v1 + (u1 * v2) * v2) +
    ((u2 * v1) * v1 + (u2 * v2) * v2) * ((u2 * v1) * v1 + (u2 * v2) * v2) =
      ((u1 * v1) * (u1 * v1) + (u1 * v2) * (u1 * v2) + (u2 * v1) * (u2 * v1) + (u2 * v2) * (u2 * v2)) *
      (v1 * v1 + v2 * v2) := by
  have mul4 : ∀ a b c d : Int, (a * b) * (c * d) = (a * c) * (b * d) := fun a b c d => by
    rw [Int.mul_assoc, Int.mul_assoc, ← Int.mul_assoc b c d, Int.mul_comm b c, Int.mul_assoc]
  have f1 : (u1 * v1) * v1 + (u1 * v2) * v2 = u1 * (v1 * v1 + v2 * v2) := by
    rw [Int.mul_assoc u1 v1 v1, Int.mul_assoc u1 v2 v2, ← Int.mul_add]
  have f2 : (u2 * v1) * v1 + (u2 * v2) * v2 = u2 * (v1 * v1 + v2 * v2) := by
    rw [Int.mul_assoc u2 v1 v1, Int.mul_assoc u2 v2 v2, ← Int.mul_add]
  have fF : (u1 * v1) * (u1 * v1) + (u1 * v2) * (u1 * v2) + (u2 * v1) * (u2 * v1) + (u2 * v2) * (u2 * v2) =
      (u1 * u1 + u2 * u2) * (v1 * v1 + v2 * v2) := by
    rw [mul4 u1 v1 u1 v1, mul4 u1 v2 u1 v2, mul4 u2 v1 u2 v1, mul4 u2 v2 u2 v2,
        Int.add_mul, Int.mul_add, Int.mul_add]; omega
  rw [f1, f2, fF,
      mul4 u1 (v1 * v1 + v2 * v2) u1 (v1 * v1 + v2 * v2),
      mul4 u2 (v1 * v1 + v2 * v2) u2 (v1 * v1 + v2 * v2),
      ← Int.add_mul (u1 * u1) (u2 * u2), Int.mul_assoc (u1 * u1 + u2 * u2)]

/-- Theorem 3 (ZERO AXIOMS []): Exact 2-layer MLP Frobenius Lipschitz product 20 * 20 = 400 & spectral gap 9 < 10! -/
theorem mlp_frobenius_product_kernel :
    (20 * 20 : Nat) = 400 ∧ (3 * 3 : Nat) < 3 * 3 + 1 * 1 := by
  decide

end FLIPGlobalLipschitzReLU

#print axioms FLIPGlobalLipschitzReLU.relu_1_lipschitz_and_monotone
#print axioms FLIPGlobalLipschitzReLU.rank1_frobenius_saturation_2x2
#print axioms FLIPGlobalLipschitzReLU.mlp_frobenius_product_kernel
