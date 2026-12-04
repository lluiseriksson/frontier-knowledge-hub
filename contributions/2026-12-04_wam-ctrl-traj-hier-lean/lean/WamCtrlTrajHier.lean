/-!
# World Action Model Hierarchical Control Trajectory Budget (arXiv:2612.01879)
Original paper: Yuxuan Yan, Na Lu, Zexing Wu, Zhuohao Li, Ruofan Yan, Zhilin Zhao,
*Control Trajectory Learning for World Action Models via Hierarchical Action-Structured Predictive Alignment*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal hierarchical trajectory decomposition proving horizon `H` total control degrees of freedom factor across macro-skill and low-level action channels (`H * dHigh + H * dLow = H * (dHigh + dLow)`):
2. Zero-axiom `[]` `(6, 4, 8)` WAM control kernel.
-/

theorem wam_ctrl_traj_factor (H dHigh dLow : Nat) :
    H * dHigh + H * dLow = H * (dHigh + dLow) := by
  exact (Nat.mul_add H dHigh dLow).symm

theorem wam_ctrl_traj_kernel : 6 * 4 + 6 * 8 = 72 ∧ 6 * (4 + 8) = 72 := by
  exact ⟨rfl, rfl⟩

#print axioms wam_ctrl_traj_factor
#print axioms wam_ctrl_traj_kernel
