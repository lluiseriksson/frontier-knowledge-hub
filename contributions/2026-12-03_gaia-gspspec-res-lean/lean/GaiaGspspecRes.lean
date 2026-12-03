/-!
# Gaia DR4 `GSP-Spec` Spectroscopy: Resolving-Power Line-Width Bound (arXiv:2612.03724)
Original paper: P. A. Palicio, A. Recio-Blanco, P. de Laverny, C. Navarrete, C. Ordenovic, and N. Nardetto,
*Gaia Data Release 4: The General Stellar Parametriser from Spectroscopy (GSP-Spec)*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal spectroscopic resolving-power reciprocity theorem (`R1 * dl1 = R2 * dl2`):
   for positive resolving powers `R1, R2 > 0` and resolvable line widths `dl1, dl2 > 0` at identical
   wavelength `R1 * dl1 = R2 * dl2`, proves `R1 < R2 ↔ dl2 < dl1`!
2. Zero-axiom `[]` `(BP/RP R = 100, dl = 115 vs RVS R = 11500, dl = 1 -> 100*115 = 11500*1)` kernel.
-/

theorem spectroscopic_resolving_power_iff_universal (R1 R2 dl1 dl2 : Nat)
    (hR1 : 0 < R1) (_hR2 : 0 < R2) (_hd1 : 0 < dl1) (hd2 : 0 < dl2)
    (hlam : R1 * dl1 = R2 * dl2) :
    R1 < R2 ↔ dl2 < dl1 := by
  constructor
  · intro hR
    match Nat.decLt dl2 dl1 with
    | isTrue h => exact h
    | isFalse h =>
        have h1 : R1 * dl1 ≤ R1 * dl2 := Nat.mul_le_mul_left R1 (by omega)
        have h2 : R1 * dl2 < R2 * dl2 := Nat.mul_lt_mul_of_pos_right hR hd2
        omega
  · intro hd
    match Nat.decLt R1 R2 with
    | isTrue h => exact h
    | isFalse h =>
        have h1 : R1 * dl2 < R1 * dl1 := Nat.mul_lt_mul_of_pos_left hd hR1
        have h2 : R2 * dl2 ≤ R1 * dl2 := Nat.mul_le_mul_right dl2 (by omega)
        omega

theorem gaia_gspspec_res_kernel :
    (100 * 115 = 11500 * 1) ∧ (100 < 11500) ∧ (1 < 115) :=
  ⟨rfl, by decide, by decide⟩

#print axioms spectroscopic_resolving_power_iff_universal
#print axioms gaia_gspspec_res_kernel
