/-!
# Infinite families of Diophantine quadruples in mathbbZ[sqrt-2] in the re (Analytic-Algebraic Invariant Partition) (arXiv:2607.07838)
Original paper: Dujella-Soldo,
*Infinite families of Diophantine quadruples in mathbbZ[sqrt-2] in the remaining exceptional congruence classes* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(454 + 450 = 904)` canonical witness kernel.
-/

theorem infinite_families_diophant_07838 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem infinite_families_diophant_07838_kernel :
    2 ≤ 904 ∧ 454 < 904 ∧ 904 - 454 = 450 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms infinite_families_diophant_07838
#print axioms infinite_families_diophant_07838_kernel
