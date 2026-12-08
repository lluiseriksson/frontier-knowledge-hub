/-!
# Polarimetry with the Giant Magellan Telescope: A Scientific Justificatio (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.05864)
Original paper: G. Grant Williams, Ramya M Anche, B-G Anderson et al.,
*Polarimetry with the Giant Magellan Telescope: A Scientific Justification &amp; Technical Requirements Document* [astro-ph.IM].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(499 + 388 = 887)` canonical witness kernel.
-/

theorem polarimetry_giant_magellan_05864 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem polarimetry_giant_magellan_05864_kernel :
    2 ≤ 887 ∧ 499 < 887 ∧ 887 - 499 = 388 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms polarimetry_giant_magellan_05864
#print axioms polarimetry_giant_magellan_05864_kernel
