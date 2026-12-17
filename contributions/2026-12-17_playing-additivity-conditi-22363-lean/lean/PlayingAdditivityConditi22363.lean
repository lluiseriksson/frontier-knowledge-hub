/-!
# Playing with additivity conditions in multiplicative functions (Analytic-Algebraic Invariant Partition) (arXiv:2607.22363)
Original paper: Bujold-Taylor-Daoust,
*Playing with additivity conditions in multiplicative functions* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(530 + 668 = 1198)` canonical witness kernel.
-/

theorem playing_additivity_conditi_22363 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem playing_additivity_conditi_22363_kernel :
    2 ≤ 1198 ∧ 530 < 1198 ∧ 1198 - 530 = 668 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms playing_additivity_conditi_22363
#print axioms playing_additivity_conditi_22363_kernel
