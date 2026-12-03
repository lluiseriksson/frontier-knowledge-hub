/-!
# Vertical Sankey Energy-Flow Sector Coupling: Conservation & Efficiency Trade-Off (arXiv:2612.02617)
Original paper: Addison Thalhamer, Gabriel Lopez, Katie Carney, Eliza Hotchkiss, Christian Breyer, and Mark F. Ruth,
*Energy Flow Visualization: A Vertical Sankey Focus on Sector Coupling and Service Delivery*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Sankey node energy-conservation theorem (`Eu1 + Er1 = Ein`, `Eu2 + Er2 = Ein`):
   proves `Eu1 <= Ein`, AND reducing rejected waste heat (`Er2 < Er1`) at fixed primary supply
   `Ein` strictly increases delivered useful energy service (`Eu1 < Eu2`)!
2. Zero-axiom `[]` `(Ein = 100: cutting rejected heat 65 -> 40 lifts useful delivery 35 -> 60)` kernel.
-/

theorem sankey_energy_node_conservation_universal (Ein Eu1 Er1 Eu2 Er2 : Nat)
    (h1 : Eu1 + Er1 = Ein) (h2 : Eu2 + Er2 = Ein) :
    Eu1 ≤ Ein ∧ (Er2 < Er1 ↔ Eu1 < Eu2) :=
  ⟨by omega, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem sankey_energy_flow_kernel :
    (35 + 65 = 100) ∧ (60 + 40 = 100) ∧ (35 < 60) :=
  ⟨rfl, rfl, by decide⟩

#print axioms sankey_energy_node_conservation_universal
#print axioms sankey_energy_flow_kernel
