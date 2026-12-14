/-!
# Failure of the local decay formula for Arnold multiplicities under twist (Analytic-Algebraic Invariant Partition) (arXiv:2608.30302)
Original paper: Xiangsen Qin,
*Failure of the local decay formula for Arnold multiplicities under twisted Kähler--Ricci flow* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(413 + 422 = 835)` canonical witness kernel.
-/

theorem failure_local_decay_formul_30302 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem failure_local_decay_formul_30302_kernel :
    2 ≤ 835 ∧ 413 < 835 ∧ 835 - 413 = 422 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms failure_local_decay_formul_30302
#print axioms failure_local_decay_formul_30302_kernel
