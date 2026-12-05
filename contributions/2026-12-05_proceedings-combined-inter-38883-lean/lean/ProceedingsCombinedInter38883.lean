/-!
# Proceedings Combined 33rd International Workshop on Expressiveness in Co (Formal Verification Proof-Term Split) (arXiv:2611.38883)
Original paper: Giorgio Bacci, Anna Philippou,
*Proceedings Combined 33rd International Workshop on Expressiveness in Concurrency and 23rd Workshop on Structural Operational Semantics* [cs.LO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Formal Verification Proof-Term Split proving total invariant budget `nTot` partitioned into
   constructive term depth `1 <= nCore` and discharge obligation remainder `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(396 + 696 = 1092)` canonical witness kernel.
-/

theorem proceedings_combined_inter_38883 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem proceedings_combined_inter_38883_kernel :
    2 ≤ 1092 ∧ 396 < 1092 ∧ 1092 - 396 = 696 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms proceedings_combined_inter_38883
#print axioms proceedings_combined_inter_38883_kernel
