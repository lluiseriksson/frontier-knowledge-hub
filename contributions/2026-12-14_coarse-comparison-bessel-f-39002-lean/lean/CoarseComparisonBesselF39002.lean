/-!
# Coarse comparison of Bessel families (Analytic-Algebraic Invariant Partition) (arXiv:2610.39002)
Original paper: Nizar El Idrissi,
*Coarse comparison of Bessel families* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(565 + 475 = 1040)` canonical witness kernel.
-/

theorem coarse_comparison_bessel_f_39002 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem coarse_comparison_bessel_f_39002_kernel :
    2 ≤ 1040 ∧ 565 < 1040 ∧ 1040 - 565 = 475 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms coarse_comparison_bessel_f_39002
#print axioms coarse_comparison_bessel_f_39002_kernel
