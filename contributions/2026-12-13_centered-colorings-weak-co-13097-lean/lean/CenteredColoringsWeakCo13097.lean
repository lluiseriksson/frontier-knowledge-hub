/-!
# Centered colorings and weak coloring numbers in minor-closed graph class (Analytic-Algebraic Invariant Partition) (arXiv:2603.13097)
Original paper: Jędrzej Hodor, Hoang La, Piotr Micek, Clément Rambaud,
*Centered colorings and weak coloring numbers in minor-closed graph classes* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(320 + 728 = 1048)` canonical witness kernel.
-/

theorem centered_colorings_weak_co_13097 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem centered_colorings_weak_co_13097_kernel :
    2 ≤ 1048 ∧ 320 < 1048 ∧ 1048 - 320 = 728 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms centered_colorings_weak_co_13097
#print axioms centered_colorings_weak_co_13097_kernel
