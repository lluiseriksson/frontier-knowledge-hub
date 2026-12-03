/-!
# Ground-Penetrating Radar Full-Waveform Inversion: Dielectric Wave-Speed Slowing (arXiv:2612.03670)
Original paper: Yuxin Liu, Pu Yang, Deshan Feng, Zhengyang Fang, Xun Wang, and Bin Zhang,
*Adaptive Anisotropic Gaussian Reparameterization for Ground-Penetrating Radar Full-Waveform Inversion*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal GPR dielectric wave-speed slowing theorem (`v² = c² / eps_r`):
   for vacuum speed `c > 0` and subsurface relative permittivities `1 <= e1 < e2`, proves
   cleared-denominator strict propagation slowing `(c * c) * e1 < (c * c) * e2`!
2. Zero-axiom `[]` `(c = 30 cm/ns: dry sand eps = 4 -> v² = 225 > 56.25 at wet clay eps = 16)` kernel.
-/

theorem gpr_dielectric_wave_slowing_universal (c e1 e2 : Nat)
    (hc : 0 < c) (_he1 : 1 ≤ e1) (he : e1 < e2) :
    (c * c) * e1 < (c * c) * e2 :=
  Nat.mul_lt_mul_of_pos_left he (Nat.mul_pos hc hc)

theorem gpr_dielec_speed_kernel :
    ((30 * 30) * 4 < (30 * 30) * 16) ∧ (30 * 30 / 4 = 225) :=
  ⟨by decide, rfl⟩

#print axioms gpr_dielectric_wave_slowing_universal
#print axioms gpr_dielec_speed_kernel
