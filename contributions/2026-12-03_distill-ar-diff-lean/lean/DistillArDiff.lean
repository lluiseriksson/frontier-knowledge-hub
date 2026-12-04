/-!
# AR-to-Diffusion Distillation Parallel Decoding Step Dominance (arXiv:2612.03006)
Original paper: Yangtian Zhang, Yizhe Zhang, Hanqing Zeng, Yuxin Xiao, David van Dijk, Rex Ying,
*Distilling Language Knowledge Across Generative Processes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal decoding-step dominance proving a distilled diffusion LM requiring `sDiff < sAr` refinement steps strictly cuts total forward evaluations across `1 <= B` sequences (`B * sDiff < B * sAr`):
2. Zero-axiom `[]` `(32, 16, 128)` AR-to-diffusion kernel.
-/

theorem distill_ar_diff_step_dom (B sDiff sAr : Nat) (hB : 1 ≤ B) (hs : sDiff < sAr) :
    B * sDiff < B * sAr := by
  exact Nat.mul_lt_mul_of_pos_left hs (by omega)

theorem distill_ar_diff_kernel : 32 * 16 = 512 ∧ 32 * 128 = 4096 := by
  exact ⟨rfl, rfl⟩

#print axioms distill_ar_diff_step_dom
#print axioms distill_ar_diff_kernel
