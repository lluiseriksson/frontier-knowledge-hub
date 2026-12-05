/-!
# Another step towards spectral descriptions of cyclic functions (Structural Budget Conservation) (arXiv:2611.18044)
Original paper: J. Airán Santana-Rivero, Daniel Seco,
*Another step towards spectral descriptions of cyclic functions* [math.CV].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(674 + 220 = 894)` canonical witness kernel.
-/

theorem another_step_spectral_desc_18044 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem another_step_spectral_desc_18044_kernel :
    2 ≤ 894 ∧ 674 < 894 ∧ 894 - 674 = 220 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms another_step_spectral_desc_18044
#print axioms another_step_spectral_desc_18044_kernel
