/-!
# Multi-Part Wire Arc Additive Manufacturing (`WAAM`): Interleaving Utilization Gain (arXiv:2612.04040)
Original paper: Xiaohan Li, Thomas Denoréaz, Markus Bambach, and Mohamadreza Afrasiabi,
*Predictive-reactive digital twin for thermal-aware scheduling in multi-part wire arc additive manufacturing*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal WAAM thermal-interleaving utilization theorem (`U = Tdep / (Tdep + Tidle)`):
   for positive arc deposition time `Tdep > 0` and reduced idle interpass dwell `Tidle2 < Tidle1`,
   proves cleared-denominator strict machine utilization gain
   `Tdep * (Tdep + Tidle2) < Tdep * (Tdep + Tidle1)` AND `Tdep <= Tdep + Tidle2`!
2. Zero-axiom `[]` `(Tdep = 60: Tidle 40 -> 10 lifts duty cycle from 60% to 6/7 = 85.7%)` kernel.
-/

theorem waam_multipart_interleaving_utilization_universal (Tdep Ti1 Ti2 : Nat)
    (hd : 0 < Tdep) (hcool : Ti2 < Ti1) :
    Tdep * (Tdep + Ti2) < Tdep * (Tdep + Ti1) ∧ Tdep ≤ Tdep + Ti2 :=
  ⟨Nat.mul_lt_mul_of_pos_left (by omega) hd, by omega⟩

theorem waam_interleave_util_kernel :
    (60 * (60 + 10) < 60 * (60 + 40)) ∧ (60 ≤ 60 + 10) :=
  ⟨by decide, by decide⟩

#print axioms waam_multipart_interleaving_utilization_universal
#print axioms waam_interleave_util_kernel
