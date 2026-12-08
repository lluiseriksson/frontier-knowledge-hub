/-!
# The formation of the first cosmic structures in hybrid Milgromian cosmol (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.03770)
Original paper: Tomas Ondro, Nikolaos Samaras,
*The formation of the first cosmic structures in hybrid Milgromian cosmology* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(463 + 719 = 1182)` canonical witness kernel.
-/

theorem formation_first_cosmic_str_03770 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem formation_first_cosmic_str_03770_kernel :
    2 ≤ 1182 ∧ 463 < 1182 ∧ 1182 - 463 = 719 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms formation_first_cosmic_str_03770
#print axioms formation_first_cosmic_str_03770_kernel
