/-!
# Adaptive-Reasoning VLA Thinking-Token Budget Reduction (arXiv:2612.05733)
Original paper: Simon Sukup, Albert Wilcox, Giuliano Albanese, Carl Brander, Isar Meijer, Reuben Tan, Marc Pollefeys, Oier Mees,
*Think Less, Act Better: Adaptive Reasoning for Vision-Language-Action Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Adaptive-Reasoning Token Savings proving emitting `rAdp < rFull` reasoning tokens per step across `T >= 1` VLA control cycles strictly saves `T * (rFull - rAdp)` tokens (`T * rAdp < T * rFull`):
2. Zero-axiom `[]` `(50 * 16 + 50 * 48 = 50 * 64)` adaptive-VLA kernel.
-/

theorem adapt_reas_vla (T rAdp rFull : Nat) (hT : 1 ≤ T) (hR : rAdp < rFull) :
    T * rAdp < T * rFull ∧ T * rAdp + T * (rFull - rAdp) = T * rFull := by
  have h1 : T * rAdp < T * rFull := Nat.mul_lt_mul_of_pos_left hR (by omega)
  have h2 : T * rAdp + T * (rFull - rAdp) = T * rFull := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hR)]
  exact ⟨h1, h2⟩

theorem adapt_reas_vla_kernel : 50 * 16 < 50 * 64 ∧ 50 * 16 + 50 * (64 - 16) = 50 * 64 := by
  exact ⟨by decide, rfl⟩

#print axioms adapt_reas_vla
#print axioms adapt_reas_vla_kernel
