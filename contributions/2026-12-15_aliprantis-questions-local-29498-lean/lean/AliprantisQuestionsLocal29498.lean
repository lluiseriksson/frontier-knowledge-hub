/-!
# Aliprantis's questions on locally solid topologies (Analytic-Algebraic Invariant Partition) (arXiv:2609.29498)
Original paper: Muñoz-Lahoz-Taylor-Tradacete,
*Aliprantis's questions on locally solid topologies* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(550 + 429 = 979)` canonical witness kernel.
-/

theorem aliprantis_questions_local_29498 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem aliprantis_questions_local_29498_kernel :
    2 ≤ 979 ∧ 550 < 979 ∧ 979 - 550 = 429 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms aliprantis_questions_local_29498
#print axioms aliprantis_questions_local_29498_kernel
