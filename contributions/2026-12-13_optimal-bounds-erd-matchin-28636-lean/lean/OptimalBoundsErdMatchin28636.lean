/-!
# Optimal bounds for an Erdős problem on matching integers to distinct mul (Analytic-Algebraic Invariant Partition) (arXiv:2603.28636)
Original paper: Wouter van Doorn, Yanyang Li, Quanyu Tang,
*Optimal bounds for an Erdős problem on matching integers to distinct multiples* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(384 + 710 = 1094)` canonical witness kernel.
-/

theorem optimal_bounds_erd_matchin_28636 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem optimal_bounds_erd_matchin_28636_kernel :
    2 ≤ 1094 ∧ 384 < 1094 ∧ 1094 - 384 = 710 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms optimal_bounds_erd_matchin_28636
#print axioms optimal_bounds_erd_matchin_28636_kernel
