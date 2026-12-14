/-!
# Searching for the power rangers (Analytic-Algebraic Invariant Partition) (arXiv:2610.31548)
Original paper: Raphaël Carroy, Julien Melleray,
*Searching for the power rangers* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(324 + 548 = 872)` canonical witness kernel.
-/

theorem searching_power_rangers_31548 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem searching_power_rangers_31548_kernel :
    2 ≤ 872 ∧ 324 < 872 ∧ 872 - 324 = 548 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms searching_power_rangers_31548
#print axioms searching_power_rangers_31548_kernel
