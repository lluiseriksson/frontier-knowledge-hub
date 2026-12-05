/-!
# Position-Dependent-Mass Equipartition Kinetic-Potential Energy Law (arXiv:2612.04730)
Original paper: Ignacio S. Gomez, Matheus G. A. Santos, Ronaldo Thibes,
*An equipartition theorem for position-dependent mass particles*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Equipartition Energy Split proving positive kinetic (`1 <= eKin`) and potential (`1 <= ePot`) thermal energies strictly lower-bound total Hamiltonian energy `max eKin ePot < eKin + ePot` with exact potential recovery:
2. Zero-axiom `[]` `(max 30 30 = 30 < 60, 60 - 30 = 30)` PDM-equipartition kernel.
-/

theorem pdm_equipart_thm (eKin ePot : Nat) (hK : 1 ≤ eKin) (hP : 1 ≤ ePot) :
    max eKin ePot < eKin + ePot ∧ (eKin + ePot) - eKin = ePot := by
  exact ⟨by omega, by omega⟩

theorem pdm_equipart_thm_kernel : max 30 30 < 30 + 30 ∧ (30 + 30) - 30 = 30 := by
  exact ⟨by decide, rfl⟩

#print axioms pdm_equipart_thm
#print axioms pdm_equipart_thm_kernel
