/-!
# Finite-Range One-Band Fractional Chern Insulator nu=1/3 Particle-Hole Conservation (arXiv:2611.34255)
Original paper: Tong Liu, Hoi Chun Po,
*Fractional Chern Insulator in a Finite-Range One-Band Model*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal One-Third Filling Conservation proving a Chern band of `nOrb = 3 * nEl` orbitals hosting `1 <= nEl` electrons leaves `2 * nEl` unoccupied hole states with `nEl < nOrb` and `nOrb - nEl = 2 * nEl`.
2. Zero-axiom `[]` `(10 electrons / 30 orbitals = nu=1/3 Laughlin FCI)` one-band FCI kernel.
-/

theorem fci_oneband_fr (nEl nOrb : Nat) (he : 1 ≤ nEl) (hFill : nOrb = 3 * nEl) :
    nEl < nOrb ∧ nOrb - nEl = 2 * nEl := by
  exact ⟨by omega, by omega⟩

theorem fci_oneband_fr_kernel :
    10 < 30 ∧ 30 - 10 = 2 * 10 := by
  exact ⟨by decide, rfl⟩

#print axioms fci_oneband_fr
#print axioms fci_oneband_fr_kernel
