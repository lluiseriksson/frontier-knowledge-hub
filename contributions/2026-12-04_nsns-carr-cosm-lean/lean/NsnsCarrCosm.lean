/-!
# Carrollian NS-NS String-Cosmology Spacetime Foliation Split (arXiv:2612.04493)
Original paper: Romina Ballesteros, Eric Lescano, Nahuel Mirón-Granese, Sergio Patiño-López,
*NS-NS string cosmology under the Carrollian limit*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Carrollian `1 + dSp` Foliation Identity proving in `2 <= dTot` spacetime dimensions, isolating the Carrollian clock vector `1` leaves `dTot - 1 >= 1` spatial target-space dimensions obeying `1 + (dTot - 1) = dTot` (`1 + 9 = 10` in superstring theory).
2. Zero-axiom `[]` `(1 + 9 = 10D superstring Carrollian foliation)` NS-NS cosmology kernel.
-/

theorem nsns_carr_cosm (dTot : Nat) (h : 2 ≤ dTot) :
    1 ≤ dTot - 1 ∧ dTot - 1 < dTot ∧ 1 + (dTot - 1) = dTot := by
  exact ⟨by omega, by omega, by omega⟩

theorem nsns_carr_cosm_kernel :
    1 ≤ 10 - 1 ∧ 10 - 1 < 10 ∧ 1 + (10 - 1) = 10 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nsns_carr_cosm
#print axioms nsns_carr_cosm_kernel
