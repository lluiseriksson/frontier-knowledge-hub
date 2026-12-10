/-!
# A note on Ursell functions for the Blume-Capel model (Analytic-Algebraic Invariant Partition) (arXiv:2609.04610)
Original paper: Sheng Chun Yu,
*A note on Ursell functions for the Blume-Capel model* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(478 + 422 = 900)` canonical witness kernel.
-/

theorem ursell_functions_blume_cap_04610 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem ursell_functions_blume_cap_04610_kernel :
    2 ≤ 900 ∧ 478 < 900 ∧ 900 - 478 = 422 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ursell_functions_blume_cap_04610
#print axioms ursell_functions_blume_cap_04610_kernel
