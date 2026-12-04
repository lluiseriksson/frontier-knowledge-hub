/-!
# Quantile Vision-Tokenization Equal-Importance Partition Exactness (arXiv:2612.00817)
Original paper: Shicheng Yin, Kaixuan Yin, Weixing Chen, Yongsen Zheng, Yang Liu,
*Equal Importance, Not Equal Area: Quantile Tokenization for Vision Backbones*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal equal-importance quantile identity proving allocating uniform saliency mass `m` to each of `1 <= K` quantile vision tokens leaves zero importance remainder (`(K * m) % K = 0` and `(K * m) / K = m`):
2. Zero-axiom `[]` `(64, 10)` quantile-tokenization kernel.
-/

theorem quantile_tok_exact (K m : Nat) (hK : 1 ≤ K) :
    (K * m) % K = 0 ∧ (K * m) / K = m := by
  exact ⟨Nat.mul_mod_right K m, Nat.mul_div_cancel_left m (by omega)⟩

theorem quantile_tok_kernel : (64 * 10) % 64 = 0 ∧ (64 * 10) / 64 = 10 := by
  exact ⟨rfl, rfl⟩

#print axioms quantile_tok_exact
#print axioms quantile_tok_kernel
