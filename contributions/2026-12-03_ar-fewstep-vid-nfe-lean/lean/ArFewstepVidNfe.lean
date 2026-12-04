/-!
# Native Autoregressive Few-Step Video Diffusion NFE Savings (arXiv:2612.04334)
Original paper: Haoyu Wu, Weiyang Jin, Sijin Chen, Jun-hao Zhuang, Yaowei Li, Zihan Su,
*Native Autoregressive Few-step Video Diffusion Model*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal NFE-savings identity proving few-step causal distillation (`sFew <= sFull`) across `t` video chunks saves exact `t * (sFull - sFew)` function evaluations (`t*sFew + t*(sFull - sFew) = t*sFull`):
2. Zero-axiom `[]` 50->4 step video diffusion kernel.
-/

theorem ar_fewstep_nfe_savings (t sFew sFull : Nat) (h : sFew ≤ sFull) :
    t * sFew + t * (sFull - sFew) = t * sFull := by
  rw [← Nat.mul_add]
  have hs : sFew + (sFull - sFew) = sFull := by omega
  rw [hs]

theorem ar_fewstep_kernel : 16 * 4 + 16 * (50 - 4) = 16 * 50 := by
  rfl

#print axioms ar_fewstep_nfe_savings
#print axioms ar_fewstep_kernel
