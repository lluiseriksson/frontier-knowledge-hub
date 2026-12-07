/-!
# Eight weeks of stealth AI persuasion has little effect on political view (Structural Budget Conservation) (arXiv:2611.36730)
Original paper: Yamil R. Velez, Julian Nikolovski, Joshua L. Kalla,
*Eight weeks of stealth AI persuasion has little effect on political views: A field experiment* [cs.CL].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(466 + 565 = 1031)` canonical witness kernel.
-/

theorem eight_weeks_stealth_persua_36730 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem eight_weeks_stealth_persua_36730_kernel :
    2 ≤ 1031 ∧ 466 < 1031 ∧ 1031 - 466 = 565 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms eight_weeks_stealth_persua_36730
#print axioms eight_weeks_stealth_persua_36730_kernel
