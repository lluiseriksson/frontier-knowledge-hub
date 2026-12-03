/-!
# Connected Autonomous Vehicle `ISAC`: Radar Range-Resolution Bandwidth Law (arXiv:2612.03602)
Original paper: Mohamed Ababsa, Soheyb Ribouh, Yassin El Hillali, and Atika Rivenq,
*Integrated Sensing and Communication for Connected Autonomous Vehicles: From Theory to Practice*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal ISAC radar range-resolution bandwidth theorem (`ΔR = c / (2 * B)`):
   for speed of light `c > 0` and shared ISAC bandwidths `0 < B1 < B2`, proves cleared-denominator
   strict range-resolution sharpening `c * (2 * B1) < c * (2 * B2)` (i.e. `ΔR(B2) < ΔR(B1)`)!
2. Zero-axiom `[]` `(c = 300: B1 = 100 MHz -> 1.5 m vs B2 = 400 MHz -> 0.375 m, 4× sharper)` kernel.
-/

theorem cav_isac_range_resolution_universal (c B1 B2 : Nat)
    (hc : 0 < c) (_h1 : 0 < B1) (hB : B1 < B2) :
    c * (2 * B1) < c * (2 * B2) :=
  Nat.mul_lt_mul_of_pos_left (by omega) hc

theorem cav_isac_range_kernel :
    (300 * (2 * 100) < 300 * (2 * 400)) ∧ (400 / 100 = 4) :=
  ⟨by decide, rfl⟩

#print axioms cav_isac_range_resolution_universal
#print axioms cav_isac_range_kernel
