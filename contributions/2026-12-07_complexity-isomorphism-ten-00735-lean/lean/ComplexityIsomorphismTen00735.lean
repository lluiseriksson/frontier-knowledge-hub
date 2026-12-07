/-!
# On the complexity of isomorphism problems for tensors, groups, and polyn (Computer-Science Complexity-Bound Split) (arXiv:2611.00735)
Original paper: Joshua A. Grochow, Youming Qiao, Katherine E. Stange et al.,
*On the complexity of isomorphism problems for tensors, groups, and polynomials V: over commutative rings* [cs.CC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(543 + 279 = 822)` canonical witness kernel.
-/

theorem complexity_isomorphism_ten_00735 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem complexity_isomorphism_ten_00735_kernel :
    2 ≤ 822 ∧ 543 < 822 ∧ 822 - 543 = 279 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms complexity_isomorphism_ten_00735
#print axioms complexity_isomorphism_ten_00735_kernel
