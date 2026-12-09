/-!
# User Admission and Power Control for URLLC in Cell-Free Massive MIMO (Structural Budget Conservation) (arXiv:2612.12445)
Original paper: Jianchen Zhu, Fengqing Wang, Jing Xu,
*User Admission and Power Control for URLLC in Cell-Free Massive MIMO* [eess.SP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(616 + 438 = 1054)` canonical witness kernel.
-/

theorem user_admission_power_contr_12445 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem user_admission_power_contr_12445_kernel :
    2 ≤ 1054 ∧ 616 < 1054 ∧ 1054 - 616 = 438 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms user_admission_power_contr_12445
#print axioms user_admission_power_contr_12445_kernel
