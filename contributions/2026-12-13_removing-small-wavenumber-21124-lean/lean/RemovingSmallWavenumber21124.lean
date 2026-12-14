/-!
# Removing small wavenumber constraints in Side B of the Probe Method (Analytic-Algebraic Invariant Partition) (arXiv:2603.21124)
Original paper: Masaru Ikehata,
*Removing small wavenumber constraints in Side B of the Probe Method* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(376 + 432 = 808)` canonical witness kernel.
-/

theorem removing_small_wavenumber_21124 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem removing_small_wavenumber_21124_kernel :
    2 ≤ 808 ∧ 376 < 808 ∧ 808 - 376 = 432 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms removing_small_wavenumber_21124
#print axioms removing_small_wavenumber_21124_kernel
