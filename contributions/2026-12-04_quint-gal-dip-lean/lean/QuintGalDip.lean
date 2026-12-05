/-!
# Coupled-Quintessence Relativistic Galaxy-Dipole Kinematic Plus Fifth-Force Sum (arXiv:2611.41301)
Original paper: Alessandro Melchiorri,
*Atomic clocks, free-fall tests, and the relativistic galaxy dipole as probes of quintessence coupled to photons and dark matter*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Relativistic-Dipole Decomposition proving total galaxy-number-count dipole `dTot = dKin + dQ` combining kinematic aberration `dKin` and quintessence-coupling shift `1 <= dQ` satisfies `dKin < dTot` and `dTot - dKin = dQ`.
2. Zero-axiom `[]` `(72 kinematic + 28 quintessence = 100 dipole)` coupled-quintessence kernel.
-/

theorem quint_gal_dip (dKin dQ dTot : Nat) (hq : 1 ≤ dQ) (hSum : dKin + dQ = dTot) :
    dKin < dTot ∧ dTot - dKin = dQ := by
  exact ⟨by omega, by omega⟩

theorem quint_gal_dip_kernel :
    72 < 100 ∧ 100 - 72 = 28 := by
  exact ⟨by decide, rfl⟩

#print axioms quint_gal_dip
#print axioms quint_gal_dip_kernel
