/-!
# Visual In-Context RL Pretrained-Regressor Context Scaling Identity (arXiv:2612.01153)
Original paper: Heng-Zhuang Li, Zhen Xu, Hao-Run Cai, Si-Yang Liu, Jun-Peng Jiang, Han-Jia Ye,
*Visual In-Context Reinforcement Learning with General-Purpose Pretrained Regressors*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal in-context trajectory growth proving adding one demonstration episode of horizon `H` to `K` prior episodes increases regressor context steps by exact `H` (`(K + 1) * H = K * H + H`):
2. Zero-axiom `[]` `(8, 25)` visual-ICRL kernel.
-/

theorem vicrl_ctx_grow (K H : Nat) :
    (K + 1) * H = K * H + H := by
  rw [Nat.add_mul, Nat.one_mul]

theorem vicrl_kernel : (8 + 1) * 25 = 225 ∧ 8 * 25 + 25 = 225 := by
  exact ⟨rfl, rfl⟩

#print axioms vicrl_ctx_grow
#print axioms vicrl_kernel
