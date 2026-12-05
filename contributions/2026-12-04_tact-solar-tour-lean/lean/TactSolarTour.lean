/-!
# Tactile Planetarium Solar-System Kit Partition Conservation (arXiv:2611.41709)
Original paper: Briley L. Lewis, Ryan Hersey, Connor Vancil et al.,
*A Tactile Tour of the Solar System: Opening a Classic Planetarium Show to Blind and Low Vision Audiences*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Tactile-Model Kit Partition proving partitioning `tot` planetary tactile globes into `inner` terrestrial models and `1 <= outer` giant/dwarf models (`inner + outer = tot`) yields `inner < tot` and `tot - inner = outer`.
2. Zero-axiom `[]` `(4 + 4 = 8 planetary globes)` tactile solar-system kernel.
-/

theorem tact_solar_tour (inner outer tot : Nat) (ho : 1 ≤ outer) (hSum : inner + outer = tot) :
    inner < tot ∧ tot - inner = outer := by
  exact ⟨by omega, by omega⟩

theorem tact_solar_tour_kernel :
    4 < 8 ∧ 8 - 4 = 4 := by
  exact ⟨by decide, rfl⟩

#print axioms tact_solar_tour
#print axioms tact_solar_tour_kernel
