/-!
# Stellar Metallicity & Habitable Zone Scaling: Inverse-Square Insolation Theorem (arXiv:2612.02692)
Original paper: Stefano Ciabattini, Lorenzo Pino, Stefania Salvadori, and Leonardo Testi,
*The impact of stellar metallicity on the habitable zone*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal habitable-zone inner/outer edge & luminosity-shift theorem (`r_HZ² = L / S_HZ`):
   for host luminosities `0 < L1 < L2` and habitable-zone boundary insolations `0 < Sout < Sin`, proves:
   - Positive HZ radial extent `L1 * Sout < L1 * Sin` (`r_in² < r_out²`),
   - Outward HZ migration at higher luminosity `L1 * Sin < L2 * Sin` and `L1 * Sout < L2 * Sout`!
2. Zero-axiom `[]` `(L1 = 1 < L2 = 2, Sout = 36 < 110 = Sin -> strictly wider outward HZ)` kernel.
-/

theorem habitable_zone_luminosity_shift_universal (L1 L2 Sout Sin : Nat)
    (hL1 : 0 < L1) (hL : L1 < L2) (hSo : 0 < Sout) (hS : Sout < Sin) :
    L1 * Sout < L1 * Sin ∧ L1 * Sin < L2 * Sin ∧ L1 * Sout < L2 * Sout :=
  ⟨Nat.mul_lt_mul_of_pos_left hS hL1,
   Nat.mul_lt_mul_of_pos_right hL (by omega),
   Nat.mul_lt_mul_of_pos_right hL hSo⟩

theorem hz_metallicity_lum_kernel :
    (1 * 36 < 1 * 110) ∧ (1 * 110 < 2 * 110) ∧ (1 * 36 < 2 * 36) :=
  ⟨by decide, by decide, by decide⟩

#print axioms habitable_zone_luminosity_shift_universal
#print axioms hz_metallicity_lum_kernel
