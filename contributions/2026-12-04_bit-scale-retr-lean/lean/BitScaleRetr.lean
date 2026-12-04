/-!
# Bit-Aware Memory-Bounded Dense Retrieval Footprint Law (arXiv:2612.05551)
Original paper: Shu Zhou, Yufei Song, Jinman Leng, Xin Wang, Tao Fan, Hao Wang,
*Bit-Aware Scaling Laws for Memory-Bounded Dense Retrieval*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bit-Quantization Memory Savings proving strict bit-width reduction `bQ < bF` on a non-empty index `1 <= n` yields strictly smaller bit footprint `n * bQ < n * bF` with exact savings `n * (bF - bQ)`:
2. Zero-axiom `[]` `(1024 * 4 + 1024 * 28 = 1024 * 32)` dense-retrieval memory kernel.
-/

theorem bit_scale_retr (n bQ bF : Nat) (hN : 1 ≤ n) (hB : bQ < bF) :
    n * bQ < n * bF ∧ n * bQ + n * (bF - bQ) = n * bF := by
  have hLt : n * bQ < n * bF := Nat.mul_lt_mul_of_pos_left hB (by omega)
  have hEq : n * bQ + n * (bF - bQ) = n * bF := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hB)]
  exact ⟨hLt, hEq⟩

theorem bit_scale_retr_kernel :
    1024 * 4 < 1024 * 32 ∧ 1024 * 4 + 1024 * (32 - 4) = 1024 * 32 := by
  exact ⟨by decide, rfl⟩

#print axioms bit_scale_retr
#print axioms bit_scale_retr_kernel
