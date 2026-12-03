/-!
# AlGaN/Sapphire UV-A/UV-B/UV-C Integrated Photonics: Planck–Einstein Energy Ordering (arXiv:2612.02299)
Original paper: Richard Soref,
*Significant New Applications of AlGaN/Sapphire UV-A/UV-B/UV-C Photonic-and-Optoelectronic Integrated Circuit Chips*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal UV-band Planck–Einstein inverse-wavelength energy-ordering theorem (`E = hc / λ`):
   for `hc > 0` and UV-C / UV-B / UV-A wavelengths `0 < lamC < lamB < lamA`, proves
   cleared-denominator strict photon-energy hierarchy `hc * lamC < hc * lamB < hc * lamA`
   (i.e. `E_UVA < E_UVB < E_UVC`!).
2. Zero-axiom `[]` `(AlGaN 210 nm > 5.9 eV > 400 nm = 3.1 eV: 1240 * 10 > 59 * 210)` kernel.
-/

theorem uv_photonic_band_energy_hierarchy_universal (hc lamC lamB lamA : Nat)
    (hhc : 0 < hc) (h1 : lamC < lamB) (h2 : lamB < lamA) :
    hc * lamC < hc * lamB ∧ hc * lamB < hc * lamA ∧ hc * lamC < hc * lamA :=
  ⟨Nat.mul_lt_mul_of_pos_left h1 hhc,
   Nat.mul_lt_mul_of_pos_left h2 hhc,
   Nat.mul_lt_mul_of_pos_left (by omega) hhc⟩

theorem algan_uv_pic_kernel :
    (59 * 210 < 1240 * 10) ∧ (1240 * 10 = 31 * 400) ∧ (210 < 280) ∧ (280 < 315) ∧ (315 < 400) :=
  ⟨by decide, rfl, by decide, by decide, by decide⟩

#print axioms uv_photonic_band_energy_hierarchy_universal
#print axioms algan_uv_pic_kernel
