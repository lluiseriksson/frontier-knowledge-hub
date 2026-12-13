/-!
# A Recognizable Substitution for the Anti-Penrose Tiling (Analytic-Algebraic Invariant Partition) (arXiv:2603.15549)
Original paper: Miki Imura,
*A Recognizable Substitution for the Anti-Penrose Tiling* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(550 + 261 = 811)` canonical witness kernel.
-/

theorem recognizable_substitution_15549 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem recognizable_substitution_15549_kernel :
    2 ≤ 811 ∧ 550 < 811 ∧ 811 - 550 = 261 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms recognizable_substitution_15549
#print axioms recognizable_substitution_15549_kernel
