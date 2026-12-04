/-!
# AutoCache Agent-Designed Diffusion Backbone-Reuse Compute Savings (arXiv:2612.03856)
Original paper: Canyu Shen, Yang Chen, Gezhi Zhu, Xuemei Zhou, Teng Long, Vincent Tao Hu,
*AutoCache: Agent-Designed Caching for Image and Video Generation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal diffusion-caching speedup identity proving reusing cached activations on `k <= T` denoising steps of backbone cost `C` reduces total cost from `T * C` to `(T - k) * C` with exact savings `k * C`:
2. Zero-axiom `[]` 50-step 32-cached AutoCache kernel.
-/

theorem autocache_diffusion_savings (k T C : Nat) (h : k ≤ T) :
    T * C - (T - k) * C = k * C := by
  have h1 : (T - k) * C + k * C = T * C := by
    rw [← Nat.add_mul, Nat.sub_add_cancel h]
  omega

theorem autocache_kernel : 50 * 10 - (50 - 32) * 10 = 32 * 10 := by
  rfl

#print axioms autocache_diffusion_savings
#print axioms autocache_kernel
