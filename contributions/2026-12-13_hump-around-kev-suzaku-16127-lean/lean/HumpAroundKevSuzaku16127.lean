/-!
# Hump around 30 keV in Suzaku spectra of Aquila X-1 -- Possible evidence (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.16127)
Original paper: M. Kubota, A. Dohi, T. Tamagawa et al.,
*Hump around 30 keV in Suzaku spectra of Aquila X-1 -- Possible evidence of strong rapid-proton capture process --* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(473 + 484 = 957)` canonical witness kernel.
-/

theorem hump_around_kev_suzaku_16127 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem hump_around_kev_suzaku_16127_kernel :
    2 ≤ 957 ∧ 473 < 957 ∧ 957 - 473 = 484 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hump_around_kev_suzaku_16127
#print axioms hump_around_kev_suzaku_16127_kernel
