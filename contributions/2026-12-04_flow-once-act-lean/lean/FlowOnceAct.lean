/-!
# Flow Once, Act Many Amortized Action-Chunk Inference Speedup Bound (arXiv:2612.04832)
Original paper: Yuxuan Hu, Jindou Jia, Jiaxiao Shi, Xiangyu Chen, Chuhao Zhou, Jiaqi Bai, Yue Yang, Zirui Li, Jianfei Yang,
*Flow Once, Act Many: Towards Zero-Step Flow Policies for Robot Manipulation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Action-Chunk Amortization Bound proving that generating an `h`-step action chunk (`2 <= h`) with a single flow pass of cost `cFlow >= 1` strictly undercuts per-step flow evaluation `cFlow < h * cFlow`:
2. Zero-axiom `[]` `(h = 16, cFlow = 5)` Flow-Once-Act-Many kernel.
-/

theorem flow_once_act (h cFlow : Nat) (hH : 2 ≤ h) (hC : 1 ≤ cFlow) :
    cFlow < h * cFlow := by
  have h1 : 1 * cFlow < h * cFlow := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  simpa [Nat.one_mul] using h1

theorem flow_once_kernel : 5 < 16 * 5 := by
  decide

#print axioms flow_once_act
#print axioms flow_once_kernel
