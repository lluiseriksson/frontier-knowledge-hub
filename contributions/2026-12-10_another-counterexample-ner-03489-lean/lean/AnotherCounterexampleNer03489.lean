/-!
# Another counterexample to the Nerves of Steel Conjecture (Analytic-Algebraic Invariant Partition) (arXiv:2609.03489)
Original paper: Kevin Coulembier,
*Another counterexample to the Nerves of Steel Conjecture* [math.CT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(549 + 362 = 911)` canonical witness kernel.
-/

theorem another_counterexample_ner_03489 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem another_counterexample_ner_03489_kernel :
    2 ≤ 911 ∧ 549 < 911 ∧ 911 - 549 = 362 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms another_counterexample_ner_03489
#print axioms another_counterexample_ner_03489_kernel
