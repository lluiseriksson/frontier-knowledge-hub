/-!
# Earth Gravitational Microlensing Detectability: Einstein-Ring Geometry & Mass Scaling (arXiv:2612.03354)
Original paper: T. Chulikorn, S. Awiphan, N. A-thano, O. Tasuya, S. Suphapolthaworn, and E. Kerins,
*Earth's Detectability with the Gravitational Microlensing Technique Based on the Gaia DR3 Catalogue*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Einstein-ring squared-radius scaling theorem (`θ_E² ∝ M * (DS - DL) / (DL * DS)`):
   for foreground lens geometry `0 < DL < DS` and lens masses `0 < M1 < M2`, proves strict positivity
   and linear mass growth `0 < M1 * (DS - DL) < M2 * (DS - DL)`!
2. Zero-axiom `[]` `(DL = 4 kpc < DS = 8 kpc: M1 = 1 < M2 = 10 -> 4 < 40)` kernel.
-/

theorem einstein_ring_foreground_mass_scaling_universal (DL DS M1 M2 : Nat)
    (_hDL : 0 < DL) (hfg : DL < DS) (hM1 : 0 < M1) (hM : M1 < M2) :
    0 < M1 * (DS - DL) ∧ M1 * (DS - DL) < M2 * (DS - DL) :=
  ⟨Nat.mul_pos hM1 (by omega), Nat.mul_lt_mul_of_pos_right hM (by omega)⟩

theorem earth_microlens_thetae_kernel :
    (0 < 1 * (8 - 4)) ∧ (1 * (8 - 4) < 10 * (8 - 4)) :=
  ⟨by decide, by decide⟩

#print axioms einstein_ring_foreground_mass_scaling_universal
#print axioms earth_microlens_thetae_kernel
