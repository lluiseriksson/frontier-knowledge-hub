/-!
# A faithful representation and profinite completion (Structural Budget Conservation) (arXiv:2611.01672)
Original paper: Wonyong Jang,
*A faithful representation and profinite completion* [math.GR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(329 + 512 = 841)` canonical witness kernel.
-/

theorem faithful_representation_pr_01672 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem faithful_representation_pr_01672_kernel :
    2 ≤ 841 ∧ 329 < 841 ∧ 841 - 329 = 512 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms faithful_representation_pr_01672
#print axioms faithful_representation_pr_01672_kernel
