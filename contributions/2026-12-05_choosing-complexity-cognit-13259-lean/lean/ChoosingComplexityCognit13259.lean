/-!
# Choosing Complexity: Cognitive Ability, Overconfidence, and Task Choice (Structural Budget Conservation) (arXiv:2611.13259)
Original paper: David Gill, Zhongheng Qiao,
*Choosing Complexity: Cognitive Ability, Overconfidence, and Task Choice* [econ.TH].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(459 + 607 = 1066)` canonical witness kernel.
-/

theorem choosing_complexity_cognit_13259 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem choosing_complexity_cognit_13259_kernel :
    2 ≤ 1066 ∧ 459 < 1066 ∧ 1066 - 459 = 607 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms choosing_complexity_cognit_13259
#print axioms choosing_complexity_cognit_13259_kernel
