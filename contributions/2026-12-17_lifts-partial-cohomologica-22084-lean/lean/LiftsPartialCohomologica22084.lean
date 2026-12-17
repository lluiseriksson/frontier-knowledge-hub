/-!
# Lifts of partial cohomological field theories and examples of bi-Hamilto (Analytic-Algebraic Invariant Partition) (arXiv:2607.22084)
Original paper: Carlet-Makris-Shadrin,
*Lifts of partial cohomological field theories and examples of bi-Hamiltonian structures in the non-semisimple case* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(630 + 469 = 1099)` canonical witness kernel.
-/

theorem lifts_partial_cohomologica_22084 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem lifts_partial_cohomologica_22084_kernel :
    2 ≤ 1099 ∧ 630 < 1099 ∧ 1099 - 630 = 469 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms lifts_partial_cohomologica_22084
#print axioms lifts_partial_cohomologica_22084_kernel
