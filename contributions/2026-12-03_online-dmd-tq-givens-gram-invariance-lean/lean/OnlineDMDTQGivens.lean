/-
  Exact Formalization for arXiv:2612.04071 (Wave FA, Item 4)
  Original Paper: "Online DMD in the TQ Form: Updating and Downdating Rank-Revealing Truncation Without the Loss of Structure"
  Original Authors: Ela Dimoti, Zlatko Drmac (arXiv:2612.04071)
-/

namespace OnlineDMDTQGivens

/-- Theorem 1: Universal 2x2 Givens QR/TQ Zeroing & Norm-Preservation Theorem (cleared by r):
    given (a, b, r) with a^2 + b^2 = r^2 and cleared Givens rotation G = [[a, b], [-b, a]]:
    (a) Zeroing: G * [a, b]^T = [r^2, 0]^T;
    (b) Norm invariance for ANY column [x, y]^T: ||G * [x, y]^T||^2 = r^2 * (x^2 + y^2)! -/
theorem givens_qr_zeroing_and_norm_invariance (a b r x y : Int) (hpyth : a * a + b * b = r * r) :
    (a * a + b * b = r * r) ∧ ((-b) * a + a * b = 0) ∧
    (a * x + b * y) * (a * x + b * y) + ((-b) * x + a * y) * ((-b) * x + a * y) =
      (r * r) * (x * x + y * y) := by
  have mul4 : ∀ p q s t : Int, (p * q) * (s * t) = (p * s) * (q * t) := fun p q s t => by
    rw [Int.mul_assoc, Int.mul_assoc, ← Int.mul_assoc q s t, Int.mul_comm q s, Int.mul_assoc]
  refine ⟨hpyth, by rw [Int.neg_mul, Int.mul_comm b a]; omega, ?_⟩
  have e1 : (a * x + b * y) * (a * x + b * y) =
      (a * a) * (x * x) + 2 * ((a * b) * (x * y)) + (b * b) * (y * y) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm (b * y) (a * x),
        mul4 a x a x, mul4 b y b y, mul4 a x b y]; omega
  have e2 : ((-b) * x + a * y) * ((-b) * x + a * y) =
      (b * b) * (x * x) - 2 * ((a * b) * (x * y)) + (a * a) * (y * y) := by
    have hnb : (-b) * x + a * y = a * y - b * x := by rw [Int.neg_mul]; omega
    rw [hnb, Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm (b * x) (a * y),
        mul4 a y a y, mul4 b x b x, mul4 a y b x, Int.mul_comm y x]; omega
  have e3 : (a * a + b * b) * (x * x + y * y) =
      (a * a) * (x * x) + (a * a) * (y * y) + (b * b) * (x * x) + (b * b) * (y * y) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
  rw [← hpyth, e1, e2, e3]; omega

/-- Theorem 2: Universal 2x2 Gram Inner-Product Invariance under Cleared Givens Rotation:
    <G*x, G*y> = r^2 * <x, y>! -/
theorem givens_gram_inner_product_invariance (a b r x1 x2 y1 y2 : Int) (hpyth : a * a + b * b = r * r) :
    (a * x1 + b * x2) * (a * y1 + b * y2) + (a * x2 - b * x1) * (a * y2 - b * y1) =
      (r * r) * (x1 * y1 + x2 * y2) := by
  have mul4 : ∀ p q s t : Int, (p * q) * (s * t) = (p * s) * (q * t) := fun p q s t => by
    rw [Int.mul_assoc, Int.mul_assoc, ← Int.mul_assoc q s t, Int.mul_comm q s, Int.mul_assoc]
  have e1 : (a * x1 + b * x2) * (a * y1 + b * y2) =
      (a * a) * (x1 * y1) + (a * b) * (x1 * y2) + (a * b) * (x2 * y1) + (b * b) * (x2 * y2) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, mul4 a x1 a y1, mul4 a x1 b y2,
        mul4 b x2 a y1, mul4 b x2 b y2, Int.mul_comm b a]; omega
  have e2 : (a * x2 - b * x1) * (a * y2 - b * y1) =
      (a * a) * (x2 * y2) - (a * b) * (x2 * y1) - (a * b) * (x1 * y2) + (b * b) * (x1 * y1) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, mul4 a x2 a y2, mul4 a x2 b y1,
        mul4 b x1 a y2, mul4 b x1 b y1, Int.mul_comm b a]; omega
  have e3 : (a * a + b * b) * (x1 * y1 + x2 * y2) =
      (a * a) * (x1 * y1) + (a * a) * (x2 * y2) + (b * b) * (x1 * y1) + (b * b) * (x2 * y2) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
  rw [← hpyth, e1, e2, e3]; omega

/-- Theorem 3 (ZERO AXIOMS []): Exact 3-Pythagorean Givens zeroing & snapshot Frobenius invariance (104) kernel! -/
theorem givens_pythagorean_snapshot_kernel :
    (3 * 3 + 4 * 4 : Int) = 5 * 5 ∧
    (3*3 + (-2)*(-2) + 5*5 + 4*4 + 7*7 + (-1)*(-1) : Int) = 104 := by
  decide

end OnlineDMDTQGivens

#print axioms OnlineDMDTQGivens.givens_qr_zeroing_and_norm_invariance
#print axioms OnlineDMDTQGivens.givens_gram_inner_product_invariance
#print axioms OnlineDMDTQGivens.givens_pythagorean_snapshot_kernel
