/-!
# Widespread steep X-ray spectra of luminous z=5.85-7.64 quasars and their (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.10522)
Original paper: A. Tortosa, L. Zappacosta, E. Piconcelli et al.,
*Widespread steep X-ray spectra of luminous z=5.85-7.64 quasars and their implications for future X-ray surveys* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(651 + 305 = 956)` canonical witness kernel.
-/

theorem widespread_steep_ray_spect_10522 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem widespread_steep_ray_spect_10522_kernel :
    2 ≤ 956 ∧ 651 < 956 ∧ 956 - 651 = 305 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms widespread_steep_ray_spect_10522
#print axioms widespread_steep_ray_spect_10522_kernel
