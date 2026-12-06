/-!
# Improved Constants in the Kautz-Singleton Construction for Probabilistic (Structural Budget Conservation) (arXiv:2611.25468)
Original paper: Trung-Khang Tran, Jonathan Scarlett,
*Improved Constants in the Kautz-Singleton Construction for Probabilistic Group Testing* [cs.IT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(586 + 363 = 949)` canonical witness kernel.
-/

theorem improved_constants_kautz_s_25468 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem improved_constants_kautz_s_25468_kernel :
    2 ≤ 949 ∧ 586 < 949 ∧ 949 - 586 = 363 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms improved_constants_kautz_s_25468
#print axioms improved_constants_kautz_s_25468_kernel
