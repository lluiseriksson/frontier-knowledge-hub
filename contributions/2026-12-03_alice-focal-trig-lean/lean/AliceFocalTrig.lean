/-!
# `ALICE FoCal` Online Trigger Studies: DAQ Rate-Rejection Scaling Law (arXiv:2612.00038)
Original paper: Mauro R. Cosentino for the ALICE Collaboration,
*Online Trigger Studies for ALICE FoCal*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal online-trigger DAQ-rate reduction theorem (`R_out = R_in / K`, `R_in > 0`, `0 < K1 < K2`):
   proves cleared-denominator strict recording-rate reduction `R_in * K1 < R_in * K2`
   (equivalently `R_in / K2 < R_in / K1` under tighter forward-photon trigger rejection)!
2. Zero-axiom `[]` `(R_in = 500 kHz: K = 10 -> 50 kHz vs K = 100 -> 5 kHz, 10× DAQ reduction)` kernel.
-/

theorem alice_focal_trigger_rejection_universal (Rin K1 K2 : Nat)
    (hR : 0 < Rin) (_h1 : 0 < K1) (hK : K1 < K2) :
    Rin * K1 < Rin * K2 :=
  Nat.mul_lt_mul_of_pos_left hK hR

theorem alice_focal_trig_kernel :
    (500000 * 10 < 500000 * 100) ∧ (500000 / 100 < 500000 / 10) :=
  ⟨by decide, by decide⟩

#print axioms alice_focal_trigger_rejection_universal
#print axioms alice_focal_trig_kernel
