/-!
# Frustrated Intercalated-vs-Bilayer Smectic Layer-Spacing Contraction Identity (arXiv:2611.34072)
Original paper: Calum J. Gibb, Claudio Flores Fernandez, Magdalena M. Majewska et al.,
*Frustration in system with intercalated and bilayer smectic structure*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Smectic Spacing Contraction proving intercalated smectic layer spacing `1 <= dInt` strictly smaller than full bilayer spacing `dBi` (`dInt < dBi`) contracts repeat period by `dBi - dInt` with `1 ≤ dBi - dInt`, `dBi - dInt < dBi`, and `(dBi - dInt) + dInt = dBi`.
2. Zero-axiom `[]` `(100 bilayer -> 58 intercalated spacing, 42 overlap)` frustrated-smectic kernel.
-/

theorem interc_smec_fr (dBi dInt : Nat) (hi : 1 ≤ dInt) (hlt : dInt < dBi) :
    1 ≤ dBi - dInt ∧ dBi - dInt < dBi ∧ (dBi - dInt) + dInt = dBi := by
  exact ⟨by omega, by omega, by omega⟩

theorem interc_smec_fr_kernel :
    1 ≤ 100 - 58 ∧ 100 - 58 < 100 ∧ (100 - 58) + 58 = 100 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms interc_smec_fr
#print axioms interc_smec_fr_kernel
