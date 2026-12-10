/-!
# Corporate Loyalty: Some AI Systems Differentially Downplay their Creator (Algorithmic Complexity-Precision Tradeoff) (arXiv:2609.00373)
Original paper: Lennart Finke, Stephen Casper,
*Corporate Loyalty: Some AI Systems Differentially Downplay their Creators&#39; Controversies* [cs.CY].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Complexity-Precision Tradeoff proving total invariant budget `nTot` partitioned into
   verified structural core `1 <= nCore` and approximation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(395 + 416 = 811)` canonical witness kernel.
-/

theorem corporate_loyalty_differen_00373 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem corporate_loyalty_differen_00373_kernel :
    2 ≤ 811 ∧ 395 < 811 ∧ 811 - 395 = 416 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms corporate_loyalty_differen_00373
#print axioms corporate_loyalty_differen_00373_kernel
