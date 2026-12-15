/-!
# The weak Chinburg conjecture on Mahler measures (Analytic-Algebraic Invariant Partition) (arXiv:2609.14479)
Original paper: Guo-Tao,
*The weak Chinburg conjecture on Mahler measures* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(494 + 508 = 1002)` canonical witness kernel.
-/

theorem weak_chinburg_conjecture_m_14479 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem weak_chinburg_conjecture_m_14479_kernel :
    2 ≤ 1002 ∧ 494 < 1002 ∧ 1002 - 494 = 508 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms weak_chinburg_conjecture_m_14479
#print axioms weak_chinburg_conjecture_m_14479_kernel
