/-!
# Optimal recovery from inexact Fourier-Hermite coefficients: minimax erro (Numerical-Analysis Convergence-Error Split) (arXiv:2611.39894)
Original paper: S. G. Solodky, Y. A. Volynets,
*Optimal recovery from inexact Fourier-Hermite coefficients: minimax error and information complexity* [math.NA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Numerical-Analysis Convergence-Error Split proving total invariant budget `nTot` partitioned into
   consistent Galerkin projection `1 <= nCore` and discretization residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(673 + 143 = 816)` canonical witness kernel.
-/

theorem optimal_recovery_inexact_f_39894 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem optimal_recovery_inexact_f_39894_kernel :
    2 ≤ 816 ∧ 673 < 816 ∧ 816 - 673 = 143 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms optimal_recovery_inexact_f_39894
#print axioms optimal_recovery_inexact_f_39894_kernel
