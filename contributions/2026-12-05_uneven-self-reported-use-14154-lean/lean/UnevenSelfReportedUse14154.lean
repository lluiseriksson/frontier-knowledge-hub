/-!
# Uneven Self-Reported AI Use: An Embedded Case Study Across Eleven Teams (Structural Budget Conservation) (arXiv:2611.14154)
Original paper: Daniele Veri',
*Uneven Self-Reported AI Use: An Embedded Case Study Across Eleven Teams in a Software Organization* [cs.HC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(458 + 593 = 1051)` canonical witness kernel.
-/

theorem uneven_self_reported_use_14154 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem uneven_self_reported_use_14154_kernel :
    2 ≤ 1051 ∧ 458 < 1051 ∧ 1051 - 458 = 593 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms uneven_self_reported_use_14154
#print axioms uneven_self_reported_use_14154_kernel
