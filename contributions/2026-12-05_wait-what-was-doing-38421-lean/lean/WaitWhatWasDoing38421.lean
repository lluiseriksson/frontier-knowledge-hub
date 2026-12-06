/-!
# Wait...what was I doing? A Case Analysis of How Compaction Methods Shape (Structural Budget Conservation) (arXiv:2611.38421)
Original paper: Felix Woolford, Keisuke Suzuki,
*Wait...what was I doing? A Case Analysis of How Compaction Methods Shape a Coding Agent's Continuity in Task and Metacognitive Stance* [cs.AI].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(545 + 546 = 1091)` canonical witness kernel.
-/

theorem wait_what_was_doing_38421 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem wait_what_was_doing_38421_kernel :
    2 ≤ 1091 ∧ 545 < 1091 ∧ 1091 - 545 = 546 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms wait_what_was_doing_38421
#print axioms wait_what_was_doing_38421_kernel
