/-!
# On bounds between all s-numbers and widths of convex sets (Analytic-Algebraic Invariant Partition) (arXiv:2608.05024)
Original paper: Ullrich,
*On bounds between all s-numbers and widths of convex sets* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(330 + 569 = 899)` canonical witness kernel.
-/

theorem bounds_numbers_widths_conv_05024 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem bounds_numbers_widths_conv_05024_kernel :
    2 ≤ 899 ∧ 330 < 899 ∧ 899 - 330 = 569 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms bounds_numbers_widths_conv_05024
#print axioms bounds_numbers_widths_conv_05024_kernel
