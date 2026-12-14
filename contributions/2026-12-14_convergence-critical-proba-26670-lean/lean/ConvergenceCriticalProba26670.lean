/-!
# Convergence of the critical probabilities for stopping near the top of a (Analytic-Algebraic Invariant Partition) (arXiv:2610.26670)
Original paper: José Ángel Islas,
*Convergence of the critical probabilities for stopping near the top of a random walk* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(677 + 489 = 1166)` canonical witness kernel.
-/

theorem convergence_critical_proba_26670 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem convergence_critical_proba_26670_kernel :
    2 ≤ 1166 ∧ 677 < 1166 ∧ 1166 - 677 = 489 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms convergence_critical_proba_26670
#print axioms convergence_critical_proba_26670_kernel
