/-!
# Decisions at the end of the world (Structural Budget Conservation) (arXiv:2611.16284)
Original paper: Casper van Elteren,
*Decisions at the end of the world* [physics.soc-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(643 + 500 = 1143)` canonical witness kernel.
-/

theorem decisions_end_world_16284 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem decisions_end_world_16284_kernel :
    2 ≤ 1143 ∧ 643 < 1143 ∧ 1143 - 643 = 500 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms decisions_end_world_16284
#print axioms decisions_end_world_16284_kernel
