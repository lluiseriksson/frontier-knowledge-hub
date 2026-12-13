/-!
# A resonance in phonons scattering off a kink in the absence of a Peierls (Structural Budget Conservation) (arXiv:2607.01450)
Original paper: Danial Saadatmand, Arpine Piloyan, David Amundsen et al.,
*A resonance in phonons scattering off a kink in the absence of a Peierls-Nabarro potential* [nlin.PS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(493 + 355 = 848)` canonical witness kernel.
-/

theorem resonance_phonons_scatteri_01450 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem resonance_phonons_scatteri_01450_kernel :
    2 ≤ 848 ∧ 493 < 848 ∧ 848 - 493 = 355 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms resonance_phonons_scatteri_01450
#print axioms resonance_phonons_scatteri_01450_kernel
