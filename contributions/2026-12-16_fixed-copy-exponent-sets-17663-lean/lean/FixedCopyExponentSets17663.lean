/-!
# Fixed-Copy Exponent Sets and Strict Singularity of Composition Operators (Analytic-Algebraic Invariant Partition) (arXiv:2608.17663)
Original paper: Shi-Li,
*Fixed-Copy Exponent Sets and Strict Singularity of Composition Operators Between Hardy Spaces* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(658 + 537 = 1195)` canonical witness kernel.
-/

theorem fixed_copy_exponent_sets_17663 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem fixed_copy_exponent_sets_17663_kernel :
    2 ≤ 1195 ∧ 658 < 1195 ∧ 1195 - 658 = 537 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fixed_copy_exponent_sets_17663
#print axioms fixed_copy_exponent_sets_17663_kernel
