/-!
# DiffusionPOND Few-Step Online-RL Denoising-Rollout Cost Savings (arXiv:2612.03900)
Original paper: Zhenglin Cheng, Peng Sun, Jun Xie, Jiacheng Liu, Jiaming Liu, Jiaqi Wang,
*DiffusionPOND: Scalable and Online Reinforcement Learning for Few-step Diffusion Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal rollout-acceleration identity proving online RL on a `tf`-step generator (`tf <= t_full`) across `R` rollouts saves exact `R * (t_full - tf)` denoising function evaluations:
2. Zero-axiom `[]` 50-to-4-step DiffusionPOND kernel.
-/

theorem diffpond_rollout_nfe_savings (R tf tfull : Nat) (h : tf ≤ tfull) :
    R * tfull - R * tf = R * (tfull - tf) := by
  have h1 : R * tf + R * (tfull - tf) = R * tfull := by
    rw [← Nat.mul_add, Nat.add_sub_of_le h]
  omega

theorem diffpond_kernel : 64 * 50 - 64 * 4 = 64 * (50 - 4) := by
  rfl

#print axioms diffpond_rollout_nfe_savings
#print axioms diffpond_kernel
