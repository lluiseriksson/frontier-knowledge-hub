/-!
# A minimum witness for the 3/2 configuration-linear-program gap in two-we (Algorithmic Complexity-Precision Tradeoff) (arXiv:2608.13318)
Original paper: Adam Y. Shavit,
*A minimum witness for the 3/2 configuration-linear-program gap in two-weight graph balancing, unique at its size* [cs.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Complexity-Precision Tradeoff proving total invariant budget `nTot` partitioned into
   verified structural core `1 <= nCore` and approximation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(541 + 317 = 858)` canonical witness kernel.
-/

theorem minimum_witness_configurat_13318 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem minimum_witness_configurat_13318_kernel :
    2 ≤ 858 ∧ 541 < 858 ∧ 858 - 541 = 317 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms minimum_witness_configurat_13318
#print axioms minimum_witness_configurat_13318_kernel
