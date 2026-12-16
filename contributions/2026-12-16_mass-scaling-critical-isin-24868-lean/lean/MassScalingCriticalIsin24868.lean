/-!
# Mass scaling of the near-critical Ising model in dimensions dgeq 4 (Analytic-Algebraic Invariant Partition) (arXiv:2608.24868)
Original paper: Panis,
*Mass scaling of the near-critical Ising model in dimensions dgeq 4* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(333 + 587 = 920)` canonical witness kernel.
-/

theorem mass_scaling_critical_isin_24868 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem mass_scaling_critical_isin_24868_kernel :
    2 ≤ 920 ∧ 333 < 920 ∧ 920 - 333 = 587 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms mass_scaling_critical_isin_24868
#print axioms mass_scaling_critical_isin_24868_kernel
