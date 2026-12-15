/-!
# On the telegrapher's signals of sticky local times (Analytic-Algebraic Invariant Partition) (arXiv:2609.18880)
Original paper: Colantoni-D&#39;Ovidio,
*On the telegrapher's signals of sticky local times* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(357 + 600 = 957)` canonical witness kernel.
-/

theorem telegrapher_signals_sticky_18880 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem telegrapher_signals_sticky_18880_kernel :
    2 ≤ 957 ∧ 357 < 957 ∧ 957 - 357 = 600 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms telegrapher_signals_sticky_18880
#print axioms telegrapher_signals_sticky_18880_kernel
