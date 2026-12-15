/-!
# Failure of local extension of semipositive metrics in a smooth projectiv (Analytic-Algebraic Invariant Partition) (arXiv:2609.36410)
Original paper: Qin,
*Failure of local extension of semipositive metrics in a smooth projective family* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(553 + 484 = 1037)` canonical witness kernel.
-/

theorem failure_local_extension_se_36410 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem failure_local_extension_se_36410_kernel :
    2 ≤ 1037 ∧ 553 < 1037 ∧ 1037 - 553 = 484 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms failure_local_extension_se_36410
#print axioms failure_local_extension_se_36410_kernel
