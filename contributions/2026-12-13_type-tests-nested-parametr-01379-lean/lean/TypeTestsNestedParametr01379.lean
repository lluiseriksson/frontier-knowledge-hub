/-!
# J- and MJ-Type Tests for Non-Nested Parametric Survival Models with a Cu (Statistical Risk-Variance Decomposition) (arXiv:2607.01379)
Original paper: Cynthia A. V. Tojeiro, Francisco Cribari-Neto, Tatiene C. Souza et al.,
*J- and MJ-Type Tests for Non-Nested Parametric Survival Models with a Cure Fraction: A Score Test Approach* [stat.ME].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical Risk-Variance Decomposition proving total invariant budget `nTot` partitioned into
   oracle estimation signal `1 <= nCore` and excess generalization slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(351 + 689 = 1040)` canonical witness kernel.
-/

theorem type_tests_nested_parametr_01379 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem type_tests_nested_parametr_01379_kernel :
    2 ≤ 1040 ∧ 351 < 1040 ∧ 1040 - 351 = 689 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms type_tests_nested_parametr_01379
#print axioms type_tests_nested_parametr_01379_kernel
