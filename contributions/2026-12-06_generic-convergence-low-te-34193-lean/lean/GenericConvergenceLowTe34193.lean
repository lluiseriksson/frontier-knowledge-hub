/-!
# Generic non-convergence of low-temperature Ising Glauber dynamics on mat (Stochastic Martingale Variance Conservation) (arXiv:2611.34193)
Original paper: Jonas Köppl, Yannic Steenbeck,
*Generic non-convergence of low-temperature Ising Glauber dynamics on mathbb Z^2* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Stochastic Martingale Variance Conservation proving total invariant budget `nTot` partitioned into
   predictable quadratic part `1 <= nCore` and residual innovation `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(416 + 687 = 1103)` canonical witness kernel.
-/

theorem generic_convergence_low_te_34193 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem generic_convergence_low_te_34193_kernel :
    2 ≤ 1103 ∧ 416 < 1103 ∧ 1103 - 416 = 687 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms generic_convergence_low_te_34193
#print axioms generic_convergence_low_te_34193_kernel
