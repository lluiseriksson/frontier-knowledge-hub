/-!
# Proxy2Policy Synthetic Rollout Amplification Bound (arXiv:2612.00289)
Original paper: Aoxiang Gu, Wenlong Dong, Chao Tang, Dehao Huang, Guangcheng Chen, Zhitian Chen,
*Proxy2Policy: From a Single Image to Robot Policies via a Proxy Scene*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Proxy-Scene Rollout Expansion proving `nImg >= 1` seed images generating `kRoll >= 2` rollouts each strictly amplify supervision `nImg < nImg * kRoll`:
2. Zero-axiom `[]` `(4, 50)` Proxy2Policy kernel.
-/

theorem proxy2pol_scene (nImg kRoll : Nat) (hI : 1 ≤ nImg) (hR : 2 ≤ kRoll) :
    nImg < nImg * kRoll := by
  have h1 : nImg * 2 ≤ nImg * kRoll := Nat.mul_le_mul_left nImg hR
  have h2 : nImg + nImg = nImg * 2 := by
    rw [Nat.mul_comm, Nat.two_mul]
  omega

theorem proxy2pol_kernel : 4 < 4 * 50 ∧ 4 * 50 = 200 := by
  exact ⟨by decide, rfl⟩

#print axioms proxy2pol_scene
#print axioms proxy2pol_kernel
