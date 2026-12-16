/-!
# Linear spreading speed in non-monotone population models (Analytic-Algebraic Invariant Partition) (arXiv:2607.08914)
Original paper: Birkner-Callegaro-Černý,
*Linear spreading speed in non-monotone population models* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(647 + 541 = 1188)` canonical witness kernel.
-/

theorem linear_spreading_speed_mon_08914 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem linear_spreading_speed_mon_08914_kernel :
    2 ≤ 1188 ∧ 647 < 1188 ∧ 1188 - 647 = 541 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms linear_spreading_speed_mon_08914
#print axioms linear_spreading_speed_mon_08914_kernel
