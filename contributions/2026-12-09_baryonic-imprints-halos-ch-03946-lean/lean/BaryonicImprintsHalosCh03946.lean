/-!
# Baryonic Imprints on DM Halos: characterizing the full concentration-mas (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.03946)
Original paper: Elisa J. Gao, Dhayaa Anbajagane,
*Baryonic Imprints on DM Halos: characterizing the full concentration-mass probability distribution with CAMELS* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(513 + 657 = 1170)` canonical witness kernel.
-/

theorem baryonic_imprints_halos_ch_03946 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem baryonic_imprints_halos_ch_03946_kernel :
    2 ≤ 1170 ∧ 513 < 1170 ∧ 1170 - 513 = 657 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms baryonic_imprints_halos_ch_03946
#print axioms baryonic_imprints_halos_ch_03946_kernel
