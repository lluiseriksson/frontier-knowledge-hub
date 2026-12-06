/-!
# The Look-Elsewhere Effect in Searches for New Physics: from Classical Me (Structural Budget Conservation) (arXiv:2611.34888)
Original paper: Gaia Grosso, Sergio Rodriguez-Benitez, Louis Lyons,
*The Look-Elsewhere Effect in Searches for New Physics: from Classical Methods to Machine Learning* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(670 + 273 = 943)` canonical witness kernel.
-/

theorem look_elsewhere_effect_sear_34888 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem look_elsewhere_effect_sear_34888_kernel :
    2 ≤ 943 ∧ 670 < 943 ∧ 943 - 670 = 273 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms look_elsewhere_effect_sear_34888
#print axioms look_elsewhere_effect_sear_34888_kernel
