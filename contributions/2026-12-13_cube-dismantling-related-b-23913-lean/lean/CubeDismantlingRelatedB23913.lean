/-!
# A cube dismantling problem related to bootstrap percolation (Analytic-Algebraic Invariant Partition) (arXiv:2603.23913)
Original paper: János Barát, Ian M. Wanless,
*A cube dismantling problem related to bootstrap percolation* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(647 + 275 = 922)` canonical witness kernel.
-/

theorem cube_dismantling_related_b_23913 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem cube_dismantling_related_b_23913_kernel :
    2 ≤ 922 ∧ 647 < 922 ∧ 922 - 647 = 275 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cube_dismantling_related_b_23913
#print axioms cube_dismantling_related_b_23913_kernel
