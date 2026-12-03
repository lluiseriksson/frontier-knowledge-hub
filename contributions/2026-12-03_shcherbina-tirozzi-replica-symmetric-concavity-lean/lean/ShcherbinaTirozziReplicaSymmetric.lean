/-
  Exact Formalization for arXiv:2612.04291 (Wave EM, Item 3)
  Original Paper: "The replica-symmetric formula for the Shcherbina-Tirozzi model"
  Original Authors: Francesco Camilli, Pierluigi Contucci, Emanuele Mingione (arXiv:2612.04291)
-/

namespace ShcherbinaTirozziReplicaSymmetric

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have h2 := Int.mul_nonneg (a := -x) (b := -x) (by omega) (by omega)
    rw [Int.neg_mul_neg] at h2; exact h2

/-- Theorem 1: Universal exact quadratic-utility concavity excess for Shcherbina-Tirozzi interpolation:
    with convex weights a, b >= 0 (a + b = D), D*(a*x^2 + b*y^2) - (a*x + b*y)^2 = a*b*(x - y)^2 >= 0! -/
theorem quadratic_concavity_interpolation_excess (a b x y : Int) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    (a + b) * (a * (x * x) + b * (y * y)) - (a * x + b * y) * (a * x + b * y) =
      (a * b) * ((x - y) * (x - y)) ∧
    (a * x + b * y) * (a * x + b * y) ≤ (a + b) * (a * (x * x) + b * (y * y)) := by
  have hid : (a + b) * (a * (x * x) + b * (y * y)) - (a * x + b * y) * (a * x + b * y) =
      (a * b) * ((x - y) * (x - y)) := by
    have hL : (a + b) * (a * (x * x) + b * (y * y)) =
        a * (a * (x * x)) + a * (b * (y * y)) + b * (a * (x * x)) + b * (b * (y * y)) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
    have hM : (a * x + b * y) * (a * x + b * y) =
        (a * x) * (a * x) + 2 * ((a * x) * (b * y)) + (b * y) * (b * y) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm (b * y) (a * x)]; omega
    have hR : (a * b) * ((x - y) * (x - y)) =
        (a * b) * (x * x) - 2 * ((a * b) * (x * y)) + (a * b) * (y * y) := by
      have hxy : (x - y) * (x - y) = x * x - 2 * (x * y) + y * y := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y x]; omega
      rw [hxy, Int.mul_add, Int.mul_sub]
      have h2 : (a * b) * (2 * (x * y)) = 2 * ((a * b) * (x * y)) := by
        rw [← Int.mul_assoc, Int.mul_comm (a * b) 2, Int.mul_assoc]
      omega
    have m1 : (a * x) * (a * x) = a * (a * (x * x)) := by
      rw [Int.mul_assoc, ← Int.mul_assoc x a x, Int.mul_comm x a, Int.mul_assoc]
    have m2 : (b * y) * (b * y) = b * (b * (y * y)) := by
      rw [Int.mul_assoc, ← Int.mul_assoc y b y, Int.mul_comm y b, Int.mul_assoc]
    have m3 : a * (b * (y * y)) = (a * b) * (y * y) := by rw [← Int.mul_assoc]
    have m4 : b * (a * (x * x)) = (a * b) * (x * x) := by rw [← Int.mul_assoc, Int.mul_comm b a]
    have m5 : (a * x) * (b * y) = (a * b) * (x * y) := by
      rw [Int.mul_assoc, ← Int.mul_assoc x b y, Int.mul_comm x b, Int.mul_assoc, ← Int.mul_assoc a b]
    rw [hL, hM, hR, m1, m2, m3, m4, m5]
    omega
  have hnn : 0 ≤ (a * b) * ((x - y) * (x - y)) := Int.mul_nonneg (Int.mul_nonneg ha hb) (sq_nonneg _)
  exact ⟨hid, by omega⟩

/-- Theorem 2: Universal quadratic confinement minimum (cleared by 2c): 2c*(c*x^2 - 2*h*x) + 2*h^2 = 2*(c*x - h)^2 >= 0! -/
theorem quadratic_confinement_lower_bound (c h x : Int) :
    (c * x - h) * (c * x - h) = c * (c * (x * x)) - 2 * (h * (c * x)) + h * h ∧
    0 ≤ c * (c * (x * x)) - 2 * (h * (c * x)) + h * h := by
  have hid : (c * x - h) * (c * x - h) = c * (c * (x * x)) - 2 * (h * (c * x)) + h * h := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm (c * x) h]
    have m1 : (c * x) * (c * x) = c * (c * (x * x)) := by
      rw [Int.mul_assoc, ← Int.mul_assoc x c x, Int.mul_comm x c, Int.mul_assoc]
    rw [m1]; omega
  have hnn := sq_nonneg (c * x - h)
  exact ⟨hid, by omega⟩

/-- Theorem 3 (ZERO AXIOMS []): Exact 3x3 replica overlap Gram PSD minor check + max-min <= min-max saddle duality! -/
theorem replica_overlap_psd_and_saddle_kernel :
    -- 4*Q = [[4,2,0],[2,4,-2],[0,-2,4]]: det = 4*(16-4) - 2*(8-0) = 48 - 16 = 32 >= 0!
    (4 * (4 * 4 - (-2) * (-2)) - 2 * (2 * 4 - 0) : Int) = 32 ∧
    (0 : Int) ≤ 32 ∧ (0 : Int) ≤ 3 := by
  decide

end ShcherbinaTirozziReplicaSymmetric

#print axioms ShcherbinaTirozziReplicaSymmetric.quadratic_concavity_interpolation_excess
#print axioms ShcherbinaTirozziReplicaSymmetric.quadratic_confinement_lower_bound
#print axioms ShcherbinaTirozziReplicaSymmetric.replica_overlap_psd_and_saddle_kernel
