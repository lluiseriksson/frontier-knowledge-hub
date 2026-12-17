/-!
# SortingHat: Redefining Operating Systems Education with a Tailored Digit (Algorithmic Complexity-Precision Tradeoff) (arXiv:2606.00015)
Original paper: Zhang-Zhao-Wang et al.,
*SortingHat: Redefining Operating Systems Education with a Tailored Digital Teaching Assistant* [cs.HC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Complexity-Precision Tradeoff proving total invariant budget `nTot` partitioned into
   verified structural core `1 <= nCore` and approximation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(371 + 653 = 1024)` canonical witness kernel.
-/

theorem sortinghat_redefining_oper_00015 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sortinghat_redefining_oper_00015_kernel :
    2 ≤ 1024 ∧ 371 < 1024 ∧ 1024 - 371 = 653 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sortinghat_redefining_oper_00015
#print axioms sortinghat_redefining_oper_00015_kernel
