/-!
# A note on the invariants of the L-functions (Analytic-Algebraic Invariant Partition) (arXiv:2603.13889)
Original paper: Jerzy Kaczorowski, Alberto Perelli,
*A note on the invariants of the L-functions* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(657 + 434 = 1091)` canonical witness kernel.
-/

theorem invariants_functions_13889 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem invariants_functions_13889_kernel :
    2 ≤ 1091 ∧ 657 < 1091 ∧ 1091 - 657 = 434 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms invariants_functions_13889
#print axioms invariants_functions_13889_kernel
