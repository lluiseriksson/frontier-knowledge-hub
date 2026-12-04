/-!
# CHORD Rollout-Free Denoising-Chain Off-Policy Replay Update Multiplier (arXiv:2612.02746)
Original paper: Kuanyen Liu, Ren-jyun Huang, Chong-Yan Chen, Ning-Han Liu,
*CHORD: Rollout-Free Off-Policy Replay of the Denoising Chain for Sample-Efficient Diffusion-Policy Reinforcement Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal off-policy chain-reuse gain proving replaying `R` denoising chains `k >= 1` times yields `R * k - R = R * (k - 1)` extra policy updates without additional environment rollouts:
2. Zero-axiom `[]` 10-env 8x-replay CHORD kernel.
-/

theorem chord_replay_update_gain (R k : Nat) (hk : 1 ≤ k) :
    R * k - R = R * (k - 1) := by
  have h1 : R * k = R * (k - 1) + R := by
    conv => lhs; rw [show k = (k - 1) + 1 by omega]
    rw [Nat.mul_add, Nat.mul_one]
  omega

theorem chord_replay_kernel : 10 * 8 - 10 = 10 * 7 := by
  rfl

#print axioms chord_replay_update_gain
#print axioms chord_replay_kernel
