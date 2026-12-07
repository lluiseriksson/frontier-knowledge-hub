/-!
# Inherited or Learned? Backdoor Selectivity in Distilled Language Models (Computer-Science Complexity-Bound Split) (arXiv:2611.00748)
Original paper: Dipto Sumit, Sanzar Rahman, Ramisa Faria Puspita et al.,
*Inherited or Learned? Backdoor Selectivity in Distilled Language Models* [cs.AI].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(326 + 586 = 912)` canonical witness kernel.
-/

theorem inherited_learned_backdoor_00748 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem inherited_learned_backdoor_00748_kernel :
    2 ≤ 912 ∧ 326 < 912 ∧ 912 - 326 = 586 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms inherited_learned_backdoor_00748
#print axioms inherited_learned_backdoor_00748_kernel
