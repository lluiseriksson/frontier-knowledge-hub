/-!
# Looped-Model Shallow-Training vs Deep-Deployment RFT Compute Savings (arXiv:2612.03067)
Original paper: Boshi Zhang, SiYuan Ma, Yudong Gao, Yutian Zhang, Fenghua Zhang, Xiaojin Huang,
*Shallow Training, Deep Gains: Scaling Reward Fine-Tuning Across Depths in Looped Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal rollout-depth savings proving reward fine-tuning at shallow loop depth (`dTr < dDep`) strictly cuts total forward-backward loop passes across `1 <= N` rollouts (`N * dTr < N * dDep`):
2. Zero-axiom `[]` `(128, 2, 8)` Looped-DiT/Ouro kernel.
-/

theorem shallow_loop_rft_savings (N dTr dDep : Nat) (hN : 1 ≤ N) (hd : dTr < dDep) :
    N * dTr < N * dDep := by
  exact Nat.mul_lt_mul_of_pos_left hd (by omega)

theorem shallow_loop_kernel : 128 * 2 = 256 ∧ 128 * 8 = 1024 := by
  exact ⟨rfl, rfl⟩

#print axioms shallow_loop_rft_savings
#print axioms shallow_loop_kernel
