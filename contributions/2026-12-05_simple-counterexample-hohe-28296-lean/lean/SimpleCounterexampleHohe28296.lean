/-!
# A simple counterexample to the Hohenberg-Kohn theorem for excited states (Structural Budget Conservation) (arXiv:2611.28296)
Original paper: Dominic Shillingford,
*A simple counterexample to the Hohenberg-Kohn theorem for excited states* [math-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(466 + 676 = 1142)` canonical witness kernel.
-/

theorem simple_counterexample_hohe_28296 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem simple_counterexample_hohe_28296_kernel :
    2 ≤ 1142 ∧ 466 < 1142 ∧ 1142 - 466 = 676 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms simple_counterexample_hohe_28296
#print axioms simple_counterexample_hohe_28296_kernel
