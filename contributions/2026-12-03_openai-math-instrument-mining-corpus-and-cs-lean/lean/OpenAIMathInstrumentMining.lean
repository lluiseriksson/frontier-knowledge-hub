/-
  Exact Formalization for arXiv:2610.17090 (User-Wave U5, Item 2)
  Original Paper: "What the Machine Invented: Mining New Mathematical Instruments from OpenAI's October 2026 Release of AI-Generated Mathematics"
  Original Author: Ying Xie (arXiv:2610.17090)
-/

namespace OpenAIMathInstrumentMining

/-- Theorem 1: Universal Pigeonhole multi-manuscript excess bound:
    If M manuscripts are distributed across F families with at most k >= 2 per family,
    and m families have >= 2 manuscripts (at most k each) while (F - m) have <= 1, then (k - 1) * m >= M - F! -/
theorem pigeonhole_multi_manuscript_families (M F m k : Int)
    (hcov : M ≤ (F - m) + k * m) :
    M - F ≤ (k - 1) * m := by
  rw [Int.sub_mul, Int.one_mul]
  omega

/-- Theorem 2: Universal Cauchy-Schwarz 2-instrument reuse concentration inequality:
    2 * (u1^2 + u2^2) - (u1 + u2)^2 = (u1 - u2)^2 >= 0! -/
theorem instrument_reuse_cauchy_schwarz_2 (u1 u2 : Int) :
    2 * (u1 * u1 + u2 * u2) - (u1 + u2) * (u1 + u2) = (u1 - u2) * (u1 - u2) ∧
    (u1 + u2) * (u1 + u2) ≤ 2 * (u1 * u1 + u2 * u2) := by
  have hid : 2 * (u1 * u1 + u2 * u2) - (u1 + u2) * (u1 + u2) = (u1 - u2) * (u1 - u2) := by
    have h1 : (u1 + u2) * (u1 + u2) = u1 * u1 + 2 * (u1 * u2) + u2 * u2 := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm u2 u1]; omega
    have h2 : (u1 - u2) * (u1 - u2) = u1 * u1 - 2 * (u1 * u2) + u2 * u2 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm u2 u1]; omega
    rw [h1, h2]; omega
  have hsq : 0 ≤ (u1 - u2) * (u1 - u2) := by
    by_cases h : 0 ≤ u1 - u2
    · exact Int.mul_nonneg h h
    · have h2 : 0 ≤ (-(u1 - u2)) * (-(u1 - u2)) := Int.mul_nonneg (by omega) (by omega)
      rw [Int.neg_mul_neg] at h2; exact h2
  exact ⟨hid, by omega⟩

/-- Theorem 3 (ZERO AXIOMS []): Exact corpus counts (722 manuscripts, 372 families, 38 = 17 + 21 examined, ratio 361/186 > 19/10). -/
theorem corpus_722_372_and_38_split_kernel :
    (722 : Nat) - 372 = 350 ∧
    (17 : Nat) + 21 = 38 ∧
    (722 : Nat) * 186 = 361 * 372 ∧
    (361 : Nat) * 10 > 19 * 186 ∧
    (38 : Nat) * 10 > 372 := by
  decide

end OpenAIMathInstrumentMining

#print axioms OpenAIMathInstrumentMining.pigeonhole_multi_manuscript_families
#print axioms OpenAIMathInstrumentMining.instrument_reuse_cauchy_schwarz_2
#print axioms OpenAIMathInstrumentMining.corpus_722_372_and_38_split_kernel
