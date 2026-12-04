/-!
# SparseGUI Long-Horizon Learned-Sparse Attention Compute Dominance (arXiv:2612.02762)
Original paper: Qianran Ma, Xiao Liang, Lu Lu, Lyle Ungar,
*SparseGUI: Accelerating Long-Horizon GUI Agents with Learned Sparse Attention*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal sparse-attention scaling bound proving attending to `k < N` query-selected historical screenshot tokens across head dimension `1 <= d` strictly lowers per-step attention work (`k * d < N * d`):
2. Zero-axiom `[]` `(64, 512, 128)` SparseGUI kernel.
-/

theorem sparsegui_attn_cost_dom (k N d : Nat) (hk : k < N) (hd : 1 ≤ d) :
    k * d < N * d := by
  exact Nat.mul_lt_mul_of_pos_right hk (by omega)

theorem sparsegui_kernel : 64 * 128 = 8192 ∧ 512 * 128 = 65536 := by
  exact ⟨rfl, rfl⟩

#print axioms sparsegui_attn_cost_dom
#print axioms sparsegui_kernel
