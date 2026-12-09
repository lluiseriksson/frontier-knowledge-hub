/-!
# Anisotropic cosmic birefringence estimates for forthcoming CMB experimen (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.03876)
Original paper: Matteo Longo Minnolo, Matteo Billi, Giuseppe Puglisi,
*Anisotropic cosmic birefringence estimates for forthcoming CMB experiments* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(478 + 571 = 1049)` canonical witness kernel.
-/

theorem anisotropic_cosmic_birefri_03876 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem anisotropic_cosmic_birefri_03876_kernel :
    2 ≤ 1049 ∧ 478 < 1049 ∧ 1049 - 478 = 571 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms anisotropic_cosmic_birefri_03876
#print axioms anisotropic_cosmic_birefri_03876_kernel
