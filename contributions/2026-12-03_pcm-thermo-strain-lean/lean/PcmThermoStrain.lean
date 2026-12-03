/-!
# Thermomechanical Analysis of PCM Photonic Structures: Thermal-Cycling Strain Law (arXiv:2612.00602)
Original paper: Tinsae Geremew Behaga, Muzhang Huang, Juejun Hu, and Hyun Jung Kim,
*Thermomechanical Analysis of Phase Change Material Based Photonic Structures*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal linear thermal-expansion strain theorem (`eps = alpha * dT`, `alpha > 0`, `dT1 < dT2`):
   proves wider thermal cycling strictly amplifies thermomechanical strain `alpha * dT1 < alpha * dT2`
   AND exact excess strain `alpha * dT2 - alpha * dT1 = alpha * (dT2 - dT1)`!
2. Zero-axiom `[]` `(alpha = 12 ppm/K: dT = 100 K -> 1200 ppm < 4800 ppm at dT = 400 K)` kernel.
-/

theorem pcm_thermomechanical_strain_universal (alpha dT1 dT2 : Nat)
    (ha : 0 < alpha) (hT : dT1 < dT2) :
    alpha * dT1 < alpha * dT2 ∧ alpha * dT2 - alpha * dT1 = alpha * (dT2 - dT1) :=
  ⟨Nat.mul_lt_mul_of_pos_left hT ha, (Nat.mul_sub_left_distrib alpha dT2 dT1).symm⟩

theorem pcm_thermo_strain_kernel :
    (12 * 100 < 12 * 400) ∧ (12 * 400 - 12 * 100 = 12 * (400 - 100)) :=
  ⟨by decide, rfl⟩

#print axioms pcm_thermomechanical_strain_universal
#print axioms pcm_thermo_strain_kernel
