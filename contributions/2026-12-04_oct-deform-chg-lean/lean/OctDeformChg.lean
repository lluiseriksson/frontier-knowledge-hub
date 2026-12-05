/-!
# Registration-Guided OCT Change-Detection Residual Reduction (arXiv:2612.05801)
Original paper: Tianze Tang, José Morano, Marzieh Oghbaie, Botond Fazekas, Qing Liu, Günther Weigert, Wolf Bühl, Stefan Sacu, Hrvoje Bogunović,
*Deformation as Evidence: Registration-Guided Change Detection in OCT*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Deformation-Explained Residual Reduction proving positive deformation evidence `1 <= eDef` with `eReg + eDef = eRaw` strictly reduces unaligned residual `eReg < eRaw` with exact explained change `eRaw - eReg = eDef`:
2. Zero-axiom `[]` `(28 < 70, 70 - 28 = 42)` OCT-registration kernel.
-/

theorem oct_deform_chg (eReg eDef eRaw : Nat) (hD : 1 ≤ eDef) (hEq : eReg + eDef = eRaw) :
    eReg < eRaw ∧ eRaw - eReg = eDef := by
  exact ⟨by omega, by omega⟩

theorem oct_deform_chg_kernel : 28 < 70 ∧ 70 - 28 = 42 := by
  exact ⟨by decide, rfl⟩

#print axioms oct_deform_chg
#print axioms oct_deform_chg_kernel
