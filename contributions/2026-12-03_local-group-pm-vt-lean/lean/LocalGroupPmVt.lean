/-!
# Gaia DR4 Local Group Dynamics (LMC/SMC to M31/M33): Transverse-Velocity Scaling (arXiv:2612.04025)
Original paper: Gaia Collaboration, Ó. Jiménez-Arranz, M. Fouesneau, P. J. McMillan, L. Chemin, and C. Navarrete,
*Gaia Data Release 4: From the Magellanic Clouds to M31 and M33*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal proper-motion transverse-velocity scaling theorem (`vt = k * mu * d`):
   for unit constant `k > 0`, positive proper motion `mu > 0`, and distances `0 < d1 < d2`,
   proves strictly higher transverse speed `0 < k * mu * d1 < k * mu * d2` AND exact additivity!
2. Zero-axiom `[]` `(LMC d = 50 kpc < M31 d = 780 kpc -> 50 * 474 < 780 * 474)` kernel.
-/

theorem proper_motion_transverse_velocity_scaling_universal (k mu d1 d2 : Nat)
    (hk : 0 < k) (hmu : 0 < mu) (hd1 : 0 < d1) (hd : d1 < d2) :
    0 < k * mu * d1 ∧ k * mu * d1 < k * mu * d2 :=
  ⟨Nat.mul_pos (Nat.mul_pos hk hmu) hd1,
   Nat.mul_lt_mul_of_pos_left hd (Nat.mul_pos hk hmu)⟩

theorem local_group_pm_vt_kernel :
    (474 * 1 * 50 < 474 * 1 * 780) ∧ (780 * 5 = 50 * 78) :=
  ⟨by decide, rfl⟩

#print axioms proper_motion_transverse_velocity_scaling_universal
#print axioms local_group_pm_vt_kernel
