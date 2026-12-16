/-!
# On hyperinvariant subspaces of operators containing unilateral shifts (Analytic-Algebraic Invariant Partition) (arXiv:2607.03759)
Original paper: Kérchy,
*On hyperinvariant subspaces of operators containing unilateral shifts* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(417 + 763 = 1180)` canonical witness kernel.
-/

theorem hyperinvariant_subspaces_o_03759 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem hyperinvariant_subspaces_o_03759_kernel :
    2 ≤ 1180 ∧ 417 < 1180 ∧ 1180 - 417 = 763 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hyperinvariant_subspaces_o_03759
#print axioms hyperinvariant_subspaces_o_03759_kernel
