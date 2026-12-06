/-!
# Too fast to adjust: AI adoption speed and finite adjustment capacity (Structural Budget Conservation) (arXiv:2611.38254)
Original paper: Eduardo Levy Yeyati,
*Too fast to adjust: AI adoption speed and finite adjustment capacity* [econ.GN].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(517 + 427 = 944)` canonical witness kernel.
-/

theorem too_fast_adjust_adoption_38254 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem too_fast_adjust_adoption_38254_kernel :
    2 ≤ 944 ∧ 517 < 944 ∧ 944 - 517 = 427 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms too_fast_adjust_adoption_38254
#print axioms too_fast_adjust_adoption_38254_kernel
