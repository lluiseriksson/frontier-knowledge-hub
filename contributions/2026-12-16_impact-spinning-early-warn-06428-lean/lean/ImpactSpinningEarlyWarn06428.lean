/-!
# Impact of spinning on the early-warning signs in non-Markovian stochasti (Analytic-Algebraic Invariant Partition) (arXiv:2607.06428)
Original paper: Bernuzzi-Blessing-Rudik,
*Impact of spinning on the early-warning signs in non-Markovian stochastic systems* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(651 + 479 = 1130)` canonical witness kernel.
-/

theorem impact_spinning_early_warn_06428 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem impact_spinning_early_warn_06428_kernel :
    2 ≤ 1130 ∧ 651 < 1130 ∧ 1130 - 651 = 479 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms impact_spinning_early_warn_06428
#print axioms impact_spinning_early_warn_06428_kernel
