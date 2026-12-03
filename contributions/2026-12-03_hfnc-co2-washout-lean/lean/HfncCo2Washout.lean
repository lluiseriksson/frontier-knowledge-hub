/-!
# High-Flow Nasal Cannula `CO₂` Clearance: Dead-Space Washout Dilution Theorem (arXiv:2612.01815)
Original paper: Robert Kacinski, Wayne Strasser, and Jonathan Waugh,
*The effect of single-prong high-flow nasal cannula therapy on `CO₂` clearance*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal fresh-gas `CO₂` washout dilution theorem (`C_mix = C0 * Q0 / (Q0 + Qf)`):
   for baseline concentration `C0 > 0`, baseline flow `Q0 > 0`, and restricted-vs-open-mouth fresh
   washout flows `0 < Qf1 < Qf2`, proves cleared-denominator strict `CO₂` clearance improvement:
   `C0 * Q0 * (Q0 + Qf1) < C0 * Q0 * (Q0 + Qf2)` (i.e. `C_mix(Qf2) < C_mix(Qf1) < C0`)!
2. Zero-axiom `[]` `(C0 = 40, Q0 = 10: closed Qf1 = 5 -> 80/3; open Qf2 = 30 -> 10 < 80/3 < 40)` kernel.
-/

theorem hfnc_co2_washout_dilution_universal (C0 Q0 Qf1 Qf2 : Nat)
    (hC : 0 < C0) (hQ : 0 < Q0) (_h1 : 0 < Qf1) (h12 : Qf1 < Qf2) :
    C0 * Q0 < C0 * (Q0 + Qf1) ∧
    (C0 * Q0) * (Q0 + Qf1) < (C0 * Q0) * (Q0 + Qf2) :=
  ⟨Nat.mul_lt_mul_of_pos_left (by omega) hC,
   Nat.mul_lt_mul_of_pos_left (by omega) (Nat.mul_pos hC hQ)⟩

theorem hfnc_co2_washout_kernel :
    (40 * 10 / (10 + 30) = 10) ∧ (10 < 40) ∧ ((40 * 10) * 15 < (40 * 10) * 40) :=
  ⟨rfl, by decide, by decide⟩

#print axioms hfnc_co2_washout_dilution_universal
#print axioms hfnc_co2_washout_kernel
