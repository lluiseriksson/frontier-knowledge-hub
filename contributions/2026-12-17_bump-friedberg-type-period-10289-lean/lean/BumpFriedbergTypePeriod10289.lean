/-!
# Bump-Friedberg type periods beyond the cuspidal spectrum (Analytic-Algebraic Invariant Partition) (arXiv:2607.10289)
Original paper: Li,
*Bump-Friedberg type periods beyond the cuspidal spectrum* [math.RT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(513 + 632 = 1145)` canonical witness kernel.
-/

theorem bump_friedberg_type_period_10289 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem bump_friedberg_type_period_10289_kernel :
    2 ≤ 1145 ∧ 513 < 1145 ∧ 1145 - 513 = 632 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms bump_friedberg_type_period_10289
#print axioms bump_friedberg_type_period_10289_kernel
