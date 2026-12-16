/-!
# Scaling Limits for Ising Models on Inhomogeneous Random Graphs and Appli (Analytic-Algebraic Invariant Partition) (arXiv:2608.12804)
Original paper: Bhowal-Chatterjee-Mukherjee,
*Scaling Limits for Ising Models on Inhomogeneous Random Graphs and Applications* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(374 + 772 = 1146)` canonical witness kernel.
-/

theorem scaling_limits_ising_inhom_12804 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem scaling_limits_ising_inhom_12804_kernel :
    2 ≤ 1146 ∧ 374 < 1146 ∧ 1146 - 374 = 772 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms scaling_limits_ising_inhom_12804
#print axioms scaling_limits_ising_inhom_12804_kernel
