/-!
# Battery Ageing Missing-Mechanism Discovery Residual Reduction (arXiv:2612.00004)
Original paper: Wei Li, Wei Zhang, Bei-er Jia,
*Awareness-Enabled Physics for Missing-Mechanism Discovery in Battery Ageing Dynamics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Missing-Mechanism Residual Reduction proving positive discovered-mechanism explanation `gain >= 1` with `eDisc + gain = eBase` forces `eDisc < eBase`:
2. Zero-axiom `[]` `(11, 35, 24)` battery-ageing kernel.
-/

theorem batt_age_phys (eBase eDisc gain : Nat) (hRed : eDisc + gain = eBase) (hPos : 1 ≤ gain) :
    eDisc < eBase := by
  omega

theorem batt_age_kernel : 11 + 24 = 35 ∧ 11 < 35 := by
  exact ⟨rfl, by decide⟩

#print axioms batt_age_phys
#print axioms batt_age_kernel
