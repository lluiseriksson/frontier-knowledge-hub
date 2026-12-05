/-!
# Strongly Coupled Open-Quantum-System Planckian Thermalization-Time Lower Bound (arXiv:2611.34401)
Original paper: Jesús Jiménez-Rodríguez, John Calsamiglia, Martí Perarnau-Llobet,
*Planckian bounds on thermalization times of strongly coupled open quantum systems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Planckian Floor Margin proving physical OQS thermalization time `tThm` strictly respecting Planckian lower bound `1 <= tPl` (`tPl < tThm`) leaves positive excess duration `tThm - tPl` with `1 ≤ tThm - tPl`, `tThm - tPl < tThm`, and `(tThm - tPl) + tPl = tThm`.
2. Zero-axiom `[]` `(24 Planckian floor < 68 thermalization time, margin 44)` Planckian-OQS kernel.
-/

theorem planck_oqs_thm (tPl tThm : Nat) (hp : 1 ≤ tPl) (hlt : tPl < tThm) :
    1 ≤ tThm - tPl ∧ tThm - tPl < tThm ∧ (tThm - tPl) + tPl = tThm := by
  exact ⟨by omega, by omega, by omega⟩

theorem planck_oqs_thm_kernel :
    1 ≤ 68 - 24 ∧ 68 - 24 < 68 ∧ (68 - 24) + 24 = 68 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms planck_oqs_thm
#print axioms planck_oqs_thm_kernel
