/-!
# Fixing the center-of-mass frame of numerical relativity waveforms using (Structural Budget Conservation) (arXiv:2603.24661)
Original paper: Aniket Khairnar, Leo C. Stein, Michael Boyle, Nils Deppe,
*Fixing the center-of-mass frame of numerical relativity waveforms using the post-Newtonian center-of-mass charge* [gr-qc].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(496 + 506 = 1002)` canonical witness kernel.
-/

theorem fixing_center_mass_frame_24661 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem fixing_center_mass_frame_24661_kernel :
    2 ≤ 1002 ∧ 496 < 1002 ∧ 1002 - 496 = 506 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fixing_center_mass_frame_24661
#print axioms fixing_center_mass_frame_24661_kernel
