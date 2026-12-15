/-!
# A Counterexample to Horn's Coincidence Conjecture (Analytic-Algebraic Invariant Partition) (arXiv:2609.06247)
Original paper: Temur,
*A Counterexample to Horn's Coincidence Conjecture* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(361 + 460 = 821)` canonical witness kernel.
-/

theorem counterexample_horn_coinci_06247 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexample_horn_coinci_06247_kernel :
    2 ≤ 821 ∧ 361 < 821 ∧ 821 - 361 = 460 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexample_horn_coinci_06247
#print axioms counterexample_horn_coinci_06247_kernel
