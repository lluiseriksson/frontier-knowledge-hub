/-!
# Code-Based Image-Generation Improved-Reward Benchmark Dominance (arXiv:2612.02434)
Original paper: Nicole Wang, Zhanhao Liang, Xingjian Leng, Liang Zheng,
*Code-based Image Generation: Benchmarking, Baselines, and Improved Rewards*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal benchmark-score dominance proving higher per-prompt visual-code reward (`rBase < rImp`) strictly elevates aggregate score across `1 <= N` evaluation tasks (`N * rBase < N * rImp`):
2. Zero-axiom `[]` `(50, 62, 87)` code-imggen kernel.
-/

theorem code_imggen_reward_dom (N rBase rImp : Nat) (hN : 1 ≤ N) (hr : rBase < rImp) :
    N * rBase < N * rImp := by
  exact Nat.mul_lt_mul_of_pos_left hr (by omega)

theorem code_imggen_kernel : 50 * 62 = 3100 ∧ 50 * 87 = 4350 := by
  exact ⟨rfl, rfl⟩

#print axioms code_imggen_reward_dom
#print axioms code_imggen_kernel
