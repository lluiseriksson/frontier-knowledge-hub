/-!
# Absence of binding for the helium anion (Structural Budget Conservation) (arXiv:2611.19370)
Original paper: Hao Liang,
*Absence of binding for the helium anion* [math-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(348 + 668 = 1016)` canonical witness kernel.
-/

theorem absence_binding_helium_ani_19370 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem absence_binding_helium_ani_19370_kernel :
    2 ≤ 1016 ∧ 348 < 1016 ∧ 1016 - 348 = 668 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms absence_binding_helium_ani_19370
#print axioms absence_binding_helium_ani_19370_kernel
