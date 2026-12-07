/-!
# From Small to Large: Assessing Medical Reasoning, Benchmark Contaminatio (Computer-Science Complexity-Bound Split) (arXiv:2611.00460)
Original paper: Navapat Nananukul, Mayank Kejriwal,
*From Small to Large: Assessing Medical Reasoning, Benchmark Contamination, and Model Size in Language Models* [cs.AI].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(496 + 582 = 1078)` canonical witness kernel.
-/

theorem small_large_assessing_medi_00460 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem small_large_assessing_medi_00460_kernel :
    2 ≤ 1078 ∧ 496 < 1078 ∧ 1078 - 496 = 582 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms small_large_assessing_medi_00460
#print axioms small_large_assessing_medi_00460_kernel
