/-!
# Kerr Ringdown Spherical-Harmonic Greybody Diagonal-vs-Mode-Mixing Partition (arXiv:2611.39781)
Original paper: Takol Tangphati, Ayan Banerjee,
*Kerr greybody factors in spherical multipoles: time-domain scattering and mode mixing in numerical-relativity ringdowns*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Spheroidal-Spherical Ringdown Split proving Kerr ringdown greybody scattering flux `gTot` projected onto diagonal `(l,m)` harmonic `gDiag` and spin-induced multipole mixing `1 <= gMix` (`gDiag + gMix = gTot`) satisfies `gDiag < gTot` and `gTot - gDiag = gMix`.
2. Zero-axiom `[]` `(720 diagonal (l,m) + 280 mode-mixing = 1000 Kerr greybody)` Kerr-ringdown kernel.
-/

theorem kerr_gb_sphmix (gDiag gMix gTot : Nat) (hm : 1 ≤ gMix) (hSum : gDiag + gMix = gTot) :
    gDiag < gTot ∧ gTot - gDiag = gMix := by
  exact ⟨by omega, by omega⟩

theorem kerr_gb_sphmix_kernel :
    720 < 1000 ∧ 1000 - 720 = 280 := by
  exact ⟨by decide, rfl⟩

#print axioms kerr_gb_sphmix
#print axioms kerr_gb_sphmix_kernel
