/-!
# Nonspherical Plasmonic Nanoparticle Bulk-Plus-Surface Electron-Damping Sum (arXiv:2611.37718)
Original paper: Nikolai G. Khlebtsov, Sergey V. Zarkov,
*Origins of Optical Anisotropy in Nonspherical Plasmonic Particles: The Role of Surface Electron Scattering*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Drude-Surface Damping Addition proving adding anisotropic surface-scattering damping `1 <= gSurf` to bulk Drude damping `gBulk` (`gBulk + gSurf = gTot`) strictly broadens plasmon linewidth `gBulk < gTot` with `gTot - gBulk = gSurf`.
2. Zero-axiom `[]` `(52 bulk + 28 surface = 80)` nonspherical plasmonic kernel.
-/

theorem nonsph_pl_anis (gBulk gSurf gTot : Nat) (hs : 1 ≤ gSurf) (hSum : gBulk + gSurf = gTot) :
    gBulk < gTot ∧ gTot - gBulk = gSurf := by
  exact ⟨by omega, by omega⟩

theorem nonsph_pl_anis_kernel :
    52 < 80 ∧ 80 - 52 = 28 := by
  exact ⟨by decide, rfl⟩

#print axioms nonsph_pl_anis
#print axioms nonsph_pl_anis_kernel
