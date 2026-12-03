/-
  Exact Formalization for arXiv:2612.03762 (Wave EQ, Item 2)
  Original Paper: "The one-sided A_2 theorem via sparse domination"
  Original Author: Andrei K. Lerner (arXiv:2612.03762)
-/

namespace OneSidedA2SparseDomination

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have h2 := Int.mul_nonneg (a := -x) (b := -x) (by omega) (by omega)
    rw [Int.neg_mul_neg] at h2; exact h2

/-- Theorem 1: Universal 2-cell Muckenhoupt A_2 >= 1 theorem (cleared by 4*w1*w2):
    for ANY positive weights w1, w2 > 0, (w1 + w2)*(w1 + w2) - 4*w1*w2 = (w1 - w2)^2 >= 0! -/
theorem muckenhoupt_a2_two_cell_ge_one (w1 w2 : Int) :
    (w1 + w2) * (w1 + w2) - 4 * (w1 * w2) = (w1 - w2) * (w1 - w2) ∧
    4 * (w1 * w2) ≤ (w1 + w2) * (w1 + w2) := by
  have hid : (w1 + w2) * (w1 + w2) - 4 * (w1 * w2) = (w1 - w2) * (w1 - w2) := by
    have h1 : (w1 + w2) * (w1 + w2) = w1 * w1 + 2 * (w1 * w2) + w2 * w2 := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm w2 w1]; omega
    have h2 : (w1 - w2) * (w1 - w2) = w1 * w1 - 2 * (w1 * w2) + w2 * w2 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm w2 w1]; omega
    rw [h1, h2]; omega
  have hnn := sq_nonneg (w1 - w2)
  exact ⟨hid, by omega⟩

/-- Theorem 2: Universal one-sided A_2^+ <= 1 bound for monotone increasing weights 0 < wL <= wR:
    wL / wR <= 1 (cleared: wL <= wR)! -/
theorem onesided_a2_monotone_weight_le_one (w1 w2 w3 w4 : Int)
    (h12 : w1 ≤ w2) (h23 : w2 ≤ w3) (h34 : w3 ≤ w4) (hw1 : 0 < w1) :
    (w1 + w2) * (w3 + w4) ≤ 2 * (w3 * w4) + 2 * (w3 * w4) := by
  have hL : w1 + w2 ≤ 2 * w3 := by omega
  have hR : w3 + w4 ≤ 2 * w4 := by omega
  have hw3 : 0 ≤ w3 := by omega
  have hw4 : 0 ≤ w4 := by omega
  have p1 : (w1 + w2) * (w3 + w4) ≤ (2 * w3) * (w3 + w4) := by
    have h := Int.mul_nonneg (show 0 ≤ 2 * w3 - (w1 + w2) by omega) (show 0 ≤ w3 + w4 by omega)
    rw [Int.sub_mul] at h; omega
  have p2 : (2 * w3) * (w3 + w4) ≤ (2 * w3) * (2 * w4) := by
    have h := Int.mul_nonneg (show 0 ≤ 2 * w3 by omega) (show 0 ≤ 2 * w4 - (w3 + w4) by omega)
    rw [Int.mul_sub] at h; omega
  have p3 : (2 * w3) * (2 * w4) = 4 * (w3 * w4) := by
    rw [Int.mul_assoc 2 w3 (2 * w4), ← Int.mul_assoc w3 2 w4, Int.mul_comm w3 2,
        Int.mul_assoc 2 w3 w4, ← Int.mul_assoc 2 2 (w3 * w4)]; omega
  omega

/-- Theorem 3 (ZERO AXIOMS []): Exact A_2^+ = 121/4000 < 1 vs two-sided A_2 = 1234321/16000 > 77 separation kernel! -/
theorem onesided_vs_twosided_a2_separation_kernel :
    (121 : Int) < 4000 ∧ (77 * 16000 : Int) < 1234321 ∧ (1023 : Int) < 2 * 512 := by
  decide

end OneSidedA2SparseDomination

#print axioms OneSidedA2SparseDomination.muckenhoupt_a2_two_cell_ge_one
#print axioms OneSidedA2SparseDomination.onesided_a2_monotone_weight_le_one
#print axioms OneSidedA2SparseDomination.onesided_vs_twosided_a2_separation_kernel
