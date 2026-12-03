/-!
# Bridging World Prediction and Robot Action: Latent vs Video Compute Savings (arXiv:2612.04141)
Original paper: Zuoxu Wang, Davood Soleymanzadeh, Minghui Zheng, and Xiao Liang,
*Look Back, Look Ahead, Act Now: Bridging World Prediction and Robot Action*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal latent world-model compute-savings theorem (`H > 0`, `clat < cvid`):
   proves strictly lower rollout compute `H * clat < H * cvid` AND exact horizon FLOP savings
   `H * cvid - H * clat = H * (cvid - clat)`!
2. Zero-axiom `[]` `(H = 16 steps: clat = 10 vs cvid = 120 -> 160 < 1920, 1760 saved)` kernel.
-/

theorem latent_wam_compute_savings_universal (H clat cvid : Nat)
    (hH : 0 < H) (hlt : clat < cvid) :
    H * clat < H * cvid ∧ H * cvid - H * clat = H * (cvid - clat) :=
  ⟨Nat.mul_lt_mul_of_pos_left hlt hH, (Nat.mul_sub_left_distrib H cvid clat).symm⟩

theorem latent_wam_save_kernel :
    (16 * 10 < 16 * 120) ∧ (16 * 120 - 16 * 10 = 16 * (120 - 10)) :=
  ⟨by decide, rfl⟩

#print axioms latent_wam_compute_savings_universal
#print axioms latent_wam_save_kernel
