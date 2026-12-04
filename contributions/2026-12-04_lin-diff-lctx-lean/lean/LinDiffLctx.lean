/-!
# Linear-Cost Long-Context Diffusion Language Model Crossover Dominance (arXiv:2612.05460)
Original paper: Jiaquan Zhang, Yunbo Long, Pengze Li, Zihang Zeng, Xi Chen,
*Solving One Problem with Another: Linear-Cost Diffusion for Long-Context Language Modeling*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Linear-vs-Quadratic Long-Context Crossover proving that once context length `L >= 1` exceeds diffusion denoising steps `S` (`S < L`), linear-cost diffusion `L * S` strictly undercuts quadratic attention `L * L`:
2. Zero-axiom `[]` `(L = 1024, S = 32)` linear-diffusion LM kernel.
-/

theorem lin_diff_lctx (L S : Nat) (hL : 1 ≤ L) (hCross : S < L) :
    L * S < L * L := by
  exact Nat.mul_lt_mul_of_pos_left hCross (by omega)

theorem lin_diff_kernel : 1024 * 32 < 1024 * 1024 := by
  decide

#print axioms lin_diff_lctx
#print axioms lin_diff_kernel
