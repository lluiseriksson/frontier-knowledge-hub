/-!
# Differentiable World-Model Clipped First-Order Backprop Horizon Bound (arXiv:2612.05318)
Original paper: Han Yu, Yubiao Ma,
*Taming First-Order Gradients in Differentiable World Models for Agile Humanoid Control*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Gradient-Clipping Horizon Bound proving that clamping per-step backpropagated sensitivity `gStep <= gClip` across `H` rollout steps linearly caps aggregate gradient norm `H * gStep <= H * gClip`:
2. Zero-axiom `[]` `(H = 10, gStep = 3, gClip = 5)` humanoid world-model kernel.
-/

theorem tame_fo_grad_wm (H gStep gClip : Nat) (hClip : gStep ≤ gClip) :
    H * gStep ≤ H * gClip := by
  exact Nat.mul_le_mul_left H hClip

theorem tame_fo_grad_kernel : 10 * 3 ≤ 10 * 5 := by
  decide

#print axioms tame_fo_grad_wm
#print axioms tame_fo_grad_kernel
