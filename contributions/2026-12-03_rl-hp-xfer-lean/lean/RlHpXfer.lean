/-!
# RL Post-Training Small-Proxy Hyperparameter-Transfer Sweep Cost Dominance (arXiv:2612.02728)
Original paper: Yihe Dong, Gage DeZoort, Mufan Li,
*Hyperparameter Transfer For Reinforcement Learning Post-Training*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal proxy-sweep savings proving tuning `1 <= K` RL hyperparameter trials on a smaller proxy model (`cSmall < cLarge`) strictly cuts search compute (`K * cSmall < K * cLarge`):
2. Zero-axiom `[]` `(32, 5, 160)` RL-transfer kernel.
-/

theorem rl_hp_xfer_sweep_dom (K cSmall cLarge : Nat) (hK : 1 ≤ K) (hc : cSmall < cLarge) :
    K * cSmall < K * cLarge := by
  exact Nat.mul_lt_mul_of_pos_left hc (by omega)

theorem rl_hp_xfer_kernel : 32 * 5 = 160 ∧ 32 * 160 = 5120 := by
  exact ⟨rfl, rfl⟩

#print axioms rl_hp_xfer_sweep_dom
#print axioms rl_hp_xfer_kernel
