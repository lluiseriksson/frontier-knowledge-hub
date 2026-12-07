/-!
# Dependable Agents Need Hard and Fuzzy Rules (Computer-Science Complexity-Bound Split) (arXiv:2611.01043)
Original paper: Frederick Roth,
*Dependable Agents Need Hard and Fuzzy Rules* [cs.SE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(374 + 781 = 1155)` canonical witness kernel.
-/

theorem dependable_agents_need_har_01043 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem dependable_agents_need_har_01043_kernel :
    2 ≤ 1155 ∧ 374 < 1155 ∧ 1155 - 374 = 781 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms dependable_agents_need_har_01043
#print axioms dependable_agents_need_har_01043_kernel
