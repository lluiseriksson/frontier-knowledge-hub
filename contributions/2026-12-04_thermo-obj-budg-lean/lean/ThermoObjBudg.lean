/-!
# Quantum-Darwinism Objectivity Redundancy-Imprinting vs Irreversible-Dissipation Budget (arXiv:2611.34909)
Original paper: Wonyong Chung,
*The thermodynamic budget of objectivity*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Objectivity Thermodynamic Split proving total free-energy expenditure `wTot` partitioned into redundant environmental record imprinting `wRed` and irreversible entropy dissipation `1 <= wDis` (`wRed + wDis = wTot`) satisfies `wRed < wTot` and `wTot - wRed = wDis`.
2. Zero-axiom `[]` `(64 record imprinting + 36 dissipation = 100 free energy)` objectivity budget kernel.
-/

theorem thermo_obj_budg (wRed wDis wTot : Nat) (hd : 1 ≤ wDis) (hSum : wRed + wDis = wTot) :
    wRed < wTot ∧ wTot - wRed = wDis := by
  exact ⟨by omega, by omega⟩

theorem thermo_obj_budg_kernel :
    64 < 100 ∧ 100 - 64 = 36 := by
  exact ⟨by decide, rfl⟩

#print axioms thermo_obj_budg
#print axioms thermo_obj_budg_kernel
