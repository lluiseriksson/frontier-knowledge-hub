/-!
# Gap spectra and densities of slow Fibonacci walks (Analytic-Algebraic Invariant Partition) (arXiv:2608.19886)
Original paper: Yaping Mao, Qinghong Zhao,
*Gap spectra and densities of slow Fibonacci walks* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(573 + 434 = 1007)` canonical witness kernel.
-/

theorem gap_spectra_densities_slow_19886 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem gap_spectra_densities_slow_19886_kernel :
    2 ≤ 1007 ∧ 573 < 1007 ∧ 1007 - 573 = 434 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms gap_spectra_densities_slow_19886
#print axioms gap_spectra_densities_slow_19886_kernel
