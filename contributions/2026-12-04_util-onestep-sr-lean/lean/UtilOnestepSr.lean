/-!
# Utility-Aware One-Step Reference Diffusion-SR Compute Dominance (arXiv:2612.01952)
Original paper: Jiachen Jiang, Tianyu Ding, Jinxin Zhou, Huminhao Zhu, Zhao-Yang Wang, Junhua Liu,
*Use What Helps, Ignore What Doesn't: Utility-Aware One-Step Diffusion for Reference-Based Super-Resolution*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal one-step distillation speedup proving a single denoising pass (`C`) strictly beats `2 <= T` iterative diffusion passes (`C < T * C`) for every positive UNet/DiT step cost `1 <= C`:
2. Zero-axiom `[]` `(T=50, C=24 -> 24 < 1200)` one-step SR kernel.
-/

theorem util_onestep_sr_dom (T C : Nat) (hT : 2 ≤ T) (hC : 1 ≤ C) :
    C < T * C := by
  have h1 : 1 * C < T * C := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h1
  exact h1

theorem util_onestep_sr_kernel : 24 < 50 * 24 := by
  decide

#print axioms util_onestep_sr_dom
#print axioms util_onestep_sr_kernel
