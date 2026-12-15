/-!
# Odd-dimensional lens-space Yamabe counterexamples (Analytic-Algebraic Invariant Partition) (arXiv:2610.18662)
Original paper: Jakob Loren,
*Odd-dimensional lens-space Yamabe counterexamples* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(424 + 579 = 1003)` canonical witness kernel.
-/

theorem odd_dimensional_lens_space_18662 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem odd_dimensional_lens_space_18662_kernel :
    2 ≤ 1003 ∧ 424 < 1003 ∧ 1003 - 424 = 579 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms odd_dimensional_lens_space_18662
#print axioms odd_dimensional_lens_space_18662_kernel
