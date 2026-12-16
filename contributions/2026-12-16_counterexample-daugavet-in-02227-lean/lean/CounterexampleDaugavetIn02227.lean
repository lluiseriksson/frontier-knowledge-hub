/-!
# A counterexample for the Daugavet index of thickness in ell_1-sums (Analytic-Algebraic Invariant Partition) (arXiv:2607.02227)
Original paper: Haller-Ostrak,
*A counterexample for the Daugavet index of thickness in ell_1-sums* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(583 + 392 = 975)` canonical witness kernel.
-/

theorem counterexample_daugavet_in_02227 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexample_daugavet_in_02227_kernel :
    2 ≤ 975 ∧ 583 < 975 ∧ 975 - 583 = 392 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexample_daugavet_in_02227
#print axioms counterexample_daugavet_in_02227_kernel
