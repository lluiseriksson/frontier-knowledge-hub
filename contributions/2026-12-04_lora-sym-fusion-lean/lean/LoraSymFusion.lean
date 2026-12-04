/-!
# LoRA Low-Rank Factorization Multiplicative Gauge-Symmetry Invariance (arXiv:2612.05001)
Original paper: Zaiyi Zheng, Binchi Zhang, Liang Wu, Jundong Li,
*Exploiting Symmetry in Low-Rank Decomposition for LoRA Fusion*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Rank-1 Gauge-Symmetry Identity proving that over `Int`, inserting any sign gauge `s` (`s * s = 1`) into a low-rank LoRA product leaves the fused weight update invariant `(b * s) * (s * a) = b * a`:
2. Zero-axiom `[]` `(b = 12, a = -7, s = -1)` LoRA gauge-symmetry kernel.
-/

theorem lora_sym_fusion (b a s : Int) (hUnit : s * s = 1) :
    (b * s) * (s * a) = b * a := by
  rw [Int.mul_assoc, ← Int.mul_assoc s s a, hUnit, Int.one_mul]

theorem lora_sym_kernel : (12 * (-1) : Int) * ((-1) * (-7)) = 12 * (-7) := by
  rfl

#print axioms lora_sym_fusion
#print axioms lora_sym_kernel
