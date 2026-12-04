/-!
# DLA Decomposed Mean-Plus-Residual Looped-LLM KV-Cache Memory Dominance (arXiv:2612.02990)
Original paper: Zhenhe Wu, Weihua He, Xinlai Kang, Yaping Jin, Haoyu Wang, Hanlin Xu,
*DLA: Decomposed Latent Attention for Looped Language Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal KV-compression dominance proving storing one full-dimensional loop mean (`dFull`) plus `1 <= L` compressed residuals (`dComp < dFull`) strictly saves KV memory over storing `L + 1` uncompressed loop states (`dFull + L * dComp < (L + 1) * dFull`):
2. Zero-axiom `[]` `(8, 512, 64)` DLA KV kernel.
-/

theorem dla_looped_kv_mem_dom (L dFull dComp : Nat) (hL : 1 ≤ L) (hd : dComp < dFull) :
    dFull + L * dComp < (L + 1) * dFull := by
  have hmul : L * dComp < L * dFull := Nat.mul_lt_mul_of_pos_left hd (by omega)
  have hexp : (L + 1) * dFull = L * dFull + dFull := by
    rw [Nat.add_mul, Nat.one_mul]
  omega

theorem dla_looped_kv_kernel : 512 + 8 * 64 = 1024 ∧ (8 + 1) * 512 = 4608 := by
  exact ⟨rfl, rfl⟩

#print axioms dla_looped_kv_mem_dom
#print axioms dla_looped_kv_kernel
