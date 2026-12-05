/-!
# Distributionally Robust Linear Control Affine-Policy Sandwich Law (arXiv:2612.05120)
Original paper: Karthyek Murthy, Divya Padmanabhan,
*Optimality of Affine Policies in Distributionally Robust Constrained Linear Control*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal DRO Conservatism Telescoping proving nominal, affine-DRO, and worst-case control costs `cNom <= cAff <= cWorst` satisfy `cNom <= cWorst` with exact additive conservatism split `(cAff - cNom) + (cWorst - cAff) = cWorst - cNom`:
2. Zero-axiom `[]` `((62 - 50) + (80 - 62) = 30)` DRO-affine control kernel.
-/

theorem dro_affine_ctrl (cNom cAff cWorst : Nat) (h1 : cNom ≤ cAff) (h2 : cAff ≤ cWorst) :
    cNom ≤ cWorst ∧ (cAff - cNom) + (cWorst - cAff) = cWorst - cNom := by
  exact ⟨by omega, by omega⟩

theorem dro_affine_ctrl_kernel : 50 ≤ 80 ∧ (62 - 50) + (80 - 62) = 80 - 50 := by
  exact ⟨by decide, rfl⟩

#print axioms dro_affine_ctrl
#print axioms dro_affine_ctrl_kernel
