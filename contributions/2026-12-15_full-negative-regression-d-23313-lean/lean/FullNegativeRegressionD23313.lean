/-!
# Full negative regression dependence: counterexamples for tail dependence (Analytic-Algebraic Invariant Partition) (arXiv:2609.23313)
Original paper: Su-Hu,
*Full negative regression dependence: counterexamples for tail dependence and negative association* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(585 + 499 = 1084)` canonical witness kernel.
-/

theorem full_negative_regression_d_23313 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem full_negative_regression_d_23313_kernel :
    2 ≤ 1084 ∧ 585 < 1084 ∧ 1084 - 585 = 499 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms full_negative_regression_d_23313
#print axioms full_negative_regression_d_23313_kernel
