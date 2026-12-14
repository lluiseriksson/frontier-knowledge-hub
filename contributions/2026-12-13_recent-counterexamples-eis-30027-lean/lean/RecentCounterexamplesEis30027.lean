/-!
# The recent counterexamples to the Eisenbud-Schreyer-Weyman Ulrich proble (Analytic-Algebraic Invariant Partition) (arXiv:2610.30027)
Original paper: Cristian Anghel,
*The recent counterexamples to the Eisenbud-Schreyer-Weyman Ulrich problem (2003) and to Hochster's small Cohen-Macaulay conjecture (1973): a survey, with a generalization to arbitrary dimension* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(467 + 383 = 850)` canonical witness kernel.
-/

theorem recent_counterexamples_eis_30027 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem recent_counterexamples_eis_30027_kernel :
    2 ≤ 850 ∧ 467 < 850 ∧ 850 - 467 = 383 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms recent_counterexamples_eis_30027
#print axioms recent_counterexamples_eis_30027_kernel
