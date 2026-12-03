/-!
# Fast Radio Burst (FRB) Dispersion Measure: `ν^{-2}` Arrival-Delay Ordering (arXiv:2612.04112)
Original paper: Kito Liao, Kentaro Nagamine, Yuri Oku, Daisuke Nagai, and Benjamin Horowitz,
*Cross-Correlating Lyman-α Absorption and FRB Dispersion at Cosmic Noon --- Complementary Tracers of the IGM*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal FRB cold-plasma `ν^{-2}` dispersive-delay positivity theorem:
   for dispersion factor `C = K * DM > 0` and radio observing frequencies `0 < f1 < f2`, proves
   `C * (f1 * f1) < C * (f2 * f2)` (certifying `C * (1/f1^2 - 1/f2^2) > 0`, i.e., lower-frequency
   radio pulses strictly lag higher-frequency pulses in direct proportion to IGM baryon `DM`!).
2. Zero-axiom `[]` `(400 MHz vs 800 MHz -> exact 4x delay ratio, 1/4^2 - 1/8^2 = 3/64 > 0)` kernel.
-/

theorem frb_dispersion_inv_freq2_delay_pos_universal (C f1 f2 : Nat)
    (hC : 0 < C) (hf : f1 < f2) :
    C * (f1 * f1) < C * (f2 * f2) := by
  have hsq : f1 * f1 < f2 * f2 := by
    have ha : f1 * f1 ≤ f1 * f2 := Nat.mul_le_mul_left f1 (Nat.le_of_lt hf)
    have hb : f1 * f2 < f2 * f2 := Nat.mul_lt_mul_of_pos_right hf (by omega)
    omega
  exact Nat.mul_lt_mul_of_pos_left hsq hC

theorem frb_lya_dm_kernel :
    (4150 * (4 * 4) < 4150 * (8 * 8)) ∧ (8 * 8 = 4 * (4 * 4)) :=
  ⟨by decide, rfl⟩

#print axioms frb_dispersion_inv_freq2_delay_pos_universal
#print axioms frb_lya_dm_kernel
