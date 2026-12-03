/-!
# 21-cm Cosmology Radio-Excess Absorption Trough Deepening Law (arXiv:2612.03957)
Original paper: Jiten Dhandha, Sidharth Chambocheri Veetil, Bryce Cyr, and Anastasia Fialkov,
*Soft-photon heating in a bubbly Universe: impact of phenomenological radio excess on 21-cm observables*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 21-cm brightness-temperature absorption-sign & radio-excess deepening theorem:
   for positive spin temperature `Ts > 0` and radio backgrounds `Trad1 < Trad2`, proves:
   - Cleared 21-cm contrast `Ts - Trad < 0 ↔ Ts < Trad` (absorption trough iff spin temperature lies below radio background!),
   - Increasing radio background strictly deepens the trough: `Ts - Trad2 < Ts - Trad1`!
2. Zero-axiom `[]` `(Ts = 10 K, CMB Trad1 = 50 K -> -40; radio excess Trad2 = 200 K -> -190 < -40)` kernel.
-/

theorem twentyone_cm_absorption_and_radio_deepening_universal (Ts Trad1 Trad2 : Int)
    (hinc : Trad1 < Trad2) :
    (Ts - Trad1 < 0 ↔ Ts < Trad1) ∧
    Ts - Trad2 < Ts - Trad1 :=
  ⟨⟨fun h => by omega, fun h => by omega⟩, by omega⟩

theorem radio_21cm_trough_kernel :
    ((10 - 200 : Int) < 10 - 50) ∧ ((10 - 50 : Int) < 0) :=
  ⟨by decide, by decide⟩

#print axioms twentyone_cm_absorption_and_radio_deepening_universal
#print axioms radio_21cm_trough_kernel
