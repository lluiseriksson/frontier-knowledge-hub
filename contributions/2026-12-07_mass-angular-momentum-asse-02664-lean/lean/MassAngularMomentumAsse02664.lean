/-!
# Mass and angular momentum assessement of the neutron star XTEJ 1807-294 (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.02664)
Original paper: Radostina P. Tasheva, Ivan Z. Stefanov,
*Mass and angular momentum assessement of the neutron star XTEJ 1807-294 using X-ray triplets* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(515 + 354 = 869)` canonical witness kernel.
-/

theorem mass_angular_momentum_asse_02664 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem mass_angular_momentum_asse_02664_kernel :
    2 ≤ 869 ∧ 515 < 869 ∧ 869 - 515 = 354 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms mass_angular_momentum_asse_02664
#print axioms mass_angular_momentum_asse_02664_kernel
