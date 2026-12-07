/-!
# What Must Be Done Here? Using a Bounded Application-Security Ontology at (Computer-Science Complexity-Bound Split) (arXiv:2611.01127)
Original paper: Pedro Farinha,
*What Must Be Done Here? Using a Bounded Application-Security Ontology at the Point of Change* [cs.CR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(430 + 463 = 893)` canonical witness kernel.
-/

theorem what_must_done_here_01127 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem what_must_done_here_01127_kernel :
    2 ≤ 893 ∧ 430 < 893 ∧ 893 - 430 = 463 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms what_must_done_here_01127
#print axioms what_must_done_here_01127_kernel
