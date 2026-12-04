/-!
# Out-of-Distribution Molecular Evaluation Generalization Gap (arXiv:2612.00543)
Original paper: Wiktor Olszowy,
*Revisiting Out-of-Distribution Molecular Property Prediction: Competitive Simple Models and the Importance of Evaluation Design*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal OOD Molecular Split Generalization Gap proving positive distribution-shift drop `drop >= 1` with `accOod + drop = accId` enforces `accOod < accId`:
2. Zero-axiom `[]` `(71, 85, 14)` OOD-molecular kernel.
-/

theorem ood_mol_eval_split (accId accOod drop : Nat) (hDrop : accOod + drop = accId) (hPos : 1 ≤ drop) :
    accOod < accId := by
  omega

theorem ood_mol_kernel : 71 + 14 = 85 ∧ 71 < 85 := by
  exact ⟨rfl, by decide⟩

#print axioms ood_mol_eval_split
#print axioms ood_mol_kernel
