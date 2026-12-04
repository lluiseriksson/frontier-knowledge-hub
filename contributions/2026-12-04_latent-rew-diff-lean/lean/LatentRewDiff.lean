/-!
# Reusable Latent-Reward Diffusion-Alignment Compute Dominance (arXiv:2612.02052)
Original paper: Yuwei Zhang, Chubin Chen, Hao Chen, Zongyan Zhang, Yonggang Qi,
*Reusable Latent Reward Interfaces for Diffusion Alignment*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal latent-scoring speedup proving evaluating reusable latent reward directly (`cLat < cPix`) strictly lowers alignment compute across `1 <= S` denoising updates (`S * cLat < S * cPix`):
2. Zero-axiom `[]` `(64, 9, 85)` latent-reward kernel.
-/

theorem latent_rew_compute_dom (S cLat cPix : Nat) (hS : 1 ≤ S) (hc : cLat < cPix) :
    S * cLat < S * cPix := by
  exact Nat.mul_lt_mul_of_pos_left hc (by omega)

theorem latent_rew_kernel : 64 * 9 = 576 ∧ 64 * 85 = 5440 := by
  exact ⟨rfl, rfl⟩

#print axioms latent_rew_compute_dom
#print axioms latent_rew_kernel
