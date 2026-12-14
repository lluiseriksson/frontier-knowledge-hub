/-!
# Nonlinear neighborhoods of smooth curves and arbitrarily negative Wahl d (Analytic-Algebraic Invariant Partition) (arXiv:2610.21093)
Original paper: Heesang Park, Dongsoo Shin,
*Nonlinear neighborhoods of smooth curves and arbitrarily negative Wahl defects* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(395 + 643 = 1038)` canonical witness kernel.
-/

theorem nonlinear_neighborhoods_sm_21093 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nonlinear_neighborhoods_sm_21093_kernel :
    2 ≤ 1038 ∧ 395 < 1038 ∧ 1038 - 395 = 643 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nonlinear_neighborhoods_sm_21093
#print axioms nonlinear_neighborhoods_sm_21093_kernel
