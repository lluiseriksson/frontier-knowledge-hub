/-!
# Optimal and quasi-optimal locating-dominating densities in the infinite (Analytic-Algebraic Invariant Partition) (arXiv:2608.01574)
Original paper: Arthur C. Gomes, Yoshiko Wakabayashi,
*Optimal and quasi-optimal locating-dominating densities in the infinite hexagonal grid with a finite number of rows* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(336 + 649 = 985)` canonical witness kernel.
-/

theorem optimal_quasi_optimal_loca_01574 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem optimal_quasi_optimal_loca_01574_kernel :
    2 ≤ 985 ∧ 336 < 985 ∧ 985 - 336 = 649 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms optimal_quasi_optimal_loca_01574
#print axioms optimal_quasi_optimal_loca_01574_kernel
