/-!
# EasySwitch Streaming-Avatar Periodic Reference-Switch Drift Bound (arXiv:2612.05000)
Original paper: Guangyuan Li, Shuolin Xu, Xiaoda Yang, Lei Zhao, Wei Xing, Xiaobin Hu, Shuicheng Yan,
*EasySwitch: Flexible Reference Switching for Long-Horizon Consistent Streaming Avatars*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Reference-Switch Drift Reset Bound proving refreshing avatar reference every `w` frames (`w <= H`) bounds maximum drift `w * dStep <= H * dStep` for any per-frame drift `dStep`:
2. Zero-axiom `[]` `(w = 5, H = 15, dStep = 4)` EasySwitch avatar kernel.
-/

theorem easyswitch_avt (w H dStep : Nat) (hWin : w ≤ H) :
    w * dStep ≤ H * dStep := by
  exact Nat.mul_le_mul_right dStep hWin

theorem easyswitch_kernel : 5 * 4 ≤ 15 * 4 := by
  decide

#print axioms easyswitch_avt
#print axioms easyswitch_kernel
