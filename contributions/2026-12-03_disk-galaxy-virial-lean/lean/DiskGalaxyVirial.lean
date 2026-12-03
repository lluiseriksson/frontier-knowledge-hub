/-!
# Disk Galaxy Rotation-Curve Energy Budgets: Exact Virial Balance `2K + U = 0` (arXiv:2612.03376)
Original paper: Saroj Khanal, Kiran Khanal, Riju Bhattarai, and Sanjay Kumar Sah,
*Rotation-Curve-Based Rotational Energy Budgets and Radial Energy Distribution in Nearby Disk Galaxies*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal circular-orbit virial energy-budget theorem:
   for positive rotational kinetic energy `K > 0` and potential energy `U` satisfying `2 * K + U = 0`,
   proves total mechanical energy `E = K + U` satisfies `E = -K < 0` (gravitationally bound!)
   AND `U = 2 * E`!
2. Zero-axiom `[]` `(K = 20, U = -40 -> 2*20 + (-40) = 0, E = -20 < 0)` kernel.
-/

theorem disk_galaxy_circular_virial_budget_universal (K U : Int)
    (hK : 0 < K) (hvir : 2 * K + U = 0) :
    K + U = -K ∧ K + U < 0 ∧ U = 2 * (K + U) :=
  ⟨by omega, by omega, by omega⟩

theorem disk_galaxy_virial_kernel :
    ((2 * 20 + (-40) : Int) = 0) ∧ ((20 + (-40) : Int) = -20) :=
  ⟨rfl, rfl⟩

#print axioms disk_galaxy_circular_virial_budget_universal
#print axioms disk_galaxy_virial_kernel
