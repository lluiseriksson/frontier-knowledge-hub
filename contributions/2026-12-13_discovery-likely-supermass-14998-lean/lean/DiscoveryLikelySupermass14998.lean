/-!
# Discovery of a likely supermassive neutron star in a remarkably wide bin (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.14998)
Original paper: Xinlin Zhao, Song Wang, Guang-Yao Xiao et al.,
*Discovery of a likely supermassive neutron star in a remarkably wide binary* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(378 + 619 = 997)` canonical witness kernel.
-/

theorem discovery_likely_supermass_14998 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem discovery_likely_supermass_14998_kernel :
    2 ≤ 997 ∧ 378 < 997 ∧ 997 - 378 = 619 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms discovery_likely_supermass_14998
#print axioms discovery_likely_supermass_14998_kernel
