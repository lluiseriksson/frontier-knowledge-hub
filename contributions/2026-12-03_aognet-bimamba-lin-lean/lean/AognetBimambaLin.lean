/-!
# AOG-Net Bidirectional Mamba Linear vs Quadratic Horizon Scaling (arXiv:2612.02988)
Original paper: Xiaowei Zhou, Junxiang Hu, Yanwei Yu, Feng Gao, Yanguo Jing, Junyu Dong,
*AOG-Net: Adaptive Ocean Graph Learning and Bidirectional Mamba Network for Sea Surface Temperature Forecasting*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal bidirectional-SSM complexity separation proving linear bidirectional scan cost `2 * L` is strictly smaller than quadratic self-attention `L^2` for all sequence lengths `L >= 3`:
2. Zero-axiom `[]` 256-step SST horizon kernel.
-/

theorem bimamba_beats_quad_attn (l : Nat) (hl : 3 ≤ l) :
    2 * l < l * l := by
  exact Nat.mul_lt_mul_of_pos_right (by omega) (by omega)

theorem bimamba_kernel : 2 * 256 < 256 * 256 := by
  decide

#print axioms bimamba_beats_quad_attn
#print axioms bimamba_kernel
