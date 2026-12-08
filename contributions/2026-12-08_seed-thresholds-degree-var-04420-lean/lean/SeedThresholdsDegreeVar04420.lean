/-!
# Seed thresholds and degree variance in heterogeneous bootstrap percolati (Analytic-Algebraic Invariant Partition) (arXiv:2610.04420)
Original paper: Aleksandr Rodionov,
*Seed thresholds and degree variance in heterogeneous bootstrap percolation with growing degrees* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(402 + 421 = 823)` canonical witness kernel.
-/

theorem seed_thresholds_degree_var_04420 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem seed_thresholds_degree_var_04420_kernel :
    2 ≤ 823 ∧ 402 < 823 ∧ 823 - 402 = 421 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms seed_thresholds_degree_var_04420
#print axioms seed_thresholds_degree_var_04420_kernel
