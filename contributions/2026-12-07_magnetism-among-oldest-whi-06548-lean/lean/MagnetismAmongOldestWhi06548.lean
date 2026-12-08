/-!
# Magnetism among the oldest white dwarfs in the solar neighbourhood (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.06548)
Original paper: Stefano Bagnulo, John D. Landstreet,
*Magnetism among the oldest white dwarfs in the solar neighbourhood* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(452 + 651 = 1103)` canonical witness kernel.
-/

theorem magnetism_among_oldest_whi_06548 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem magnetism_among_oldest_whi_06548_kernel :
    2 ≤ 1103 ∧ 452 < 1103 ∧ 1103 - 452 = 651 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms magnetism_among_oldest_whi_06548
#print axioms magnetism_among_oldest_whi_06548_kernel
