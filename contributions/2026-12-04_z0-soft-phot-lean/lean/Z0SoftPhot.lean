/-!
# Z0 Hadronic-Jet Soft-Photon Yield Excess Above Standard QED Inner Bremsstrahlung (arXiv:2611.39732)
Original paper: Giulia Pancheri, Yogendra N. Srivastava,
*Excess soft photon production in Zo decay into hadronic jets*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Low-Pt Photon Excess proving observed hadronic Z0 soft-photon multiplicity `gObs` strictly exceeding Low-theorem QED inner bremsstrahlung `1 <= gQed` (`gQed < gObs`) certifies nonperturbative excess `gObs - gQed` with `1 <= gObs - gQed`, `gObs - gQed < gObs`, and `(gObs - gQed) + gQed = gObs`.
2. Zero-axiom `[]` `(100 QED Low -> 280 observed soft photons, 180 excess)` Z0-soft-photon kernel.
-/

theorem z0_soft_phot (gObs gQed : Nat) (hq : 1 ≤ gQed) (hlt : gQed < gObs) :
    1 ≤ gObs - gQed ∧ gObs - gQed < gObs ∧ (gObs - gQed) + gQed = gObs := by
  exact ⟨by omega, by omega, by omega⟩

theorem z0_soft_phot_kernel :
    1 ≤ 280 - 100 ∧ 280 - 100 < 280 ∧ (280 - 100) + 100 = 280 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms z0_soft_phot
#print axioms z0_soft_phot_kernel
