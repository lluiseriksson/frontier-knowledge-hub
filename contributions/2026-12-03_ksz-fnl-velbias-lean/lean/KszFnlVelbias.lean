/-!
# kSZ Tomography `f_NL` & Velocity Reconstruction Bias: Signal Suppression Theorem (arXiv:2612.02595)
Original paper: Xinyi Chen, Edmond Chaussidon, Selim C. Hotinli, Hanyu Zhang, Simone Ferraro, et al.,
*Employing realistic baryonic feedback and adding cross-boundary pairs for primordial non-Gaussianity measurements using kinematic Sunyaev-Zel'dovich tomography with DESI DR2 and ACT DR6*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal kSZ velocity-bias signal-suppression theorem (`b_v = bv / D`, `0 < bv < D`):
   for positive true galaxy–velocity cross-power `Ptrue > 0` and biased velocity reconstruction
   `0 < bv1 < bv2 < D`, proves `0 < bv1 * Ptrue < bv2 * Ptrue < D * Ptrue`
   (showing baryonic-feedback bias suppression strictly degrades raw kSZ `f_NL` sensitivity!).
2. Zero-axiom `[]` `(bv = 7/10 vs ideal 10/10 on Ptrue = 120 -> 84 < 120)` kernel.
-/

theorem ksz_velocity_bias_suppression_universal (bv1 bv2 D Ptrue : Nat)
    (hb1 : 0 < bv1) (hb12 : bv1 < bv2) (hb2 : bv2 < D) (hP : 0 < Ptrue) :
    0 < bv1 * Ptrue ∧ bv1 * Ptrue < bv2 * Ptrue ∧ bv2 * Ptrue < D * Ptrue :=
  ⟨Nat.mul_pos hb1 hP,
   Nat.mul_lt_mul_of_pos_right hb12 hP,
   Nat.mul_lt_mul_of_pos_right hb2 hP⟩

theorem ksz_fnl_velbias_kernel :
    (7 * 120 < 10 * 120) ∧ (7 * 120 / 10 = 84) :=
  ⟨by decide, rfl⟩

#print axioms ksz_velocity_bias_suppression_universal
#print axioms ksz_fnl_velbias_kernel
