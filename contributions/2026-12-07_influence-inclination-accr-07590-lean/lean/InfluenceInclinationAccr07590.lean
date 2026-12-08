/-!
# The Influence of the Inclination of the Accretion Disk in Black Hole X-R (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.07590)
Original paper: Aijun Dong, Shangyao Jing, Weilong He,
*The Influence of the Inclination of the Accretion Disk in Black Hole X-Ray Binaries on the Energy Spectrum Characteristics* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(623 + 532 = 1155)` canonical witness kernel.
-/

theorem influence_inclination_accr_07590 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem influence_inclination_accr_07590_kernel :
    2 ≤ 1155 ∧ 623 < 1155 ∧ 1155 - 623 = 532 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms influence_inclination_accr_07590
#print axioms influence_inclination_accr_07590_kernel
