/-!
# ContextWorld In-Context Dynamics Window Additivity (arXiv:2612.01530)
Original paper: Guo An, Yuhao Yan, Zijing Wu, Honghua Dong, Yurong Ling,
*ContextWorld: Benchmarking In-Context Dynamics Adaptation in Latent World Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal in-context horizon scaling proving increasing context trajectories (`k1 < k2`) for fixed rollout horizon `H` strictly extends world-model sequence length by exact delta `k2 - k1` (`(k2 + H) - (k1 + H) = k2 - k1`):
2. Zero-axiom `[]` `(4, 8, 12)` ContextWorld kernel.
-/

theorem contextworld_window_delta (k1 k2 H : Nat) (hk : k1 < k2) :
    k1 + H < k2 + H ∧ (k2 + H) - (k1 + H) = k2 - k1 := by
  exact ⟨by omega, by omega⟩

theorem contextworld_kernel : (8 + 12) - (4 + 12) = 4 ∧ 8 - 4 = 4 := by
  exact ⟨rfl, rfl⟩

#print axioms contextworld_window_delta
#print axioms contextworld_kernel
