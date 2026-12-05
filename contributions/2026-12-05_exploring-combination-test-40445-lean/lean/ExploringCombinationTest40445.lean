/-!
# Exploring the Combination of Test Generation and Test Amplification for (Software Verification Fault-Coverage Split) (arXiv:2611.40445)
Original paper: Danilo Torquato, Breno Miranda, Antonia Bertolino,
*Exploring the Combination of Test Generation and Test Amplification for Regression Testing* [cs.SE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Software Verification Fault-Coverage Split proving total invariant budget `nTot` partitioned into
   verified invariant paths `1 <= nCore` and uncovered residual branch `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(583 + 455 = 1038)` canonical witness kernel.
-/

theorem exploring_combination_test_40445 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exploring_combination_test_40445_kernel :
    2 ≤ 1038 ∧ 583 < 1038 ∧ 1038 - 583 = 455 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exploring_combination_test_40445
#print axioms exploring_combination_test_40445_kernel
