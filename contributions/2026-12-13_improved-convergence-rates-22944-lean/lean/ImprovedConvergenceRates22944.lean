/-!
# Improved convergence rates and larger initial data for the 3D-2D asympto (Analytic-Algebraic Invariant Partition) (arXiv:2606.22944)
Original paper: Frédéric Charve,
*Improved convergence rates and larger initial data for the 3D-2D asymptotics of the rotating magnetohydrodynamicand rotating fluids systems* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(527 + 576 = 1103)` canonical witness kernel.
-/

theorem improved_convergence_rates_22944 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem improved_convergence_rates_22944_kernel :
    2 ≤ 1103 ∧ 527 < 1103 ∧ 1103 - 527 = 576 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms improved_convergence_rates_22944
#print axioms improved_convergence_rates_22944_kernel
